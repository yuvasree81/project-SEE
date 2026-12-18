import base64
import binascii
from io import BytesIO
import ipaddress
import math
import os
import re
import threading
import time
import warnings
from pathlib import Path
from urllib.parse import urlsplit

from flask import Flask, jsonify, render_template, request, send_from_directory
from PIL import Image, UnidentifiedImageError
from werkzeug.exceptions import HTTPException

from backend.analysis_jobs import AnalysisJobError, AnalysisJobManager
from backend.user_settings import (
    SettingsDatabaseError,
    clear_analysis_history,
    delete_all_user_data,
    get_analysis_history,
    get_settings,
    initialize_database,
    reset_settings,
    save_analysis_history,
    update_settings,
)
from database import (
    DatabaseConnectionError,
    check_database_connection,
    clear_legacy_database_data,
    get_activity_logs,
    get_user_profile,
    log_activity,
    save_user_profile,
)
from backend.vision_assistant import (
    VisionAssistantError,
    ask_about_image,
    clear_answer_cache,
    get_service_status,
)
from backend.text_recognition import (
    OCR_LANGUAGES,
    TextRecognitionError,
    extract_text,
    get_service_status as get_ocr_status,
)


PROJECT_ROOT = Path(__file__).resolve().parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
DATABASE_PATH = Path(
    os.environ.get(
        "PROJECT_SEE_DATABASE",
        str(PROJECT_ROOT / "drishti.db"),
    )
)
LEGACY_DATABASE_PATH = PROJECT_ROOT / "instance" / "project_see.sqlite3"

app = Flask(
    __name__,
    template_folder=str(FRONTEND_DIR),
    static_folder=str(FRONTEND_DIR),
    static_url_path="/assets",
)
app.config["MAX_CONTENT_LENGTH"] = 7 * 1024 * 1024
app.config["DATABASE"] = str(DATABASE_PATH)
app.config["LEGACY_DATABASE"] = str(LEGACY_DATABASE_PATH)
initialize_database(
    app.config["DATABASE"],
    legacy_database_path=(
        app.config["LEGACY_DATABASE"]
        if Path(app.config["DATABASE"]).resolve() != LEGACY_DATABASE_PATH.resolve()
        else None
    ),
)

MAX_IMAGE_DIMENSION = 4096
MAX_IMAGE_PIXELS = 16_777_216
MAX_ASSISTANT_HISTORY_ITEMS = 8
MAX_ASSISTANT_HISTORY_MESSAGE_LENGTH = 1000
_analysis_lock = threading.Lock()
_last_analysis_at = None
_analysis_jobs = AnalysisJobManager()
_vision_inference_lock = threading.Lock()
_sync_request_lock = threading.Lock()


def _origin_tuple(value):
    try:
        parsed = urlsplit(value)
        if (
            parsed.scheme not in ("http", "https")
            or not parsed.hostname
            or parsed.username
            or parsed.password
            or parsed.path not in ("", "/")
            or parsed.query
            or parsed.fragment
        ):
            return None
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
    except ValueError:
        return None
    return parsed.scheme.lower(), parsed.hostname.lower(), port


@app.before_request
def enforce_local_request_boundary():
    try:
        parsed_host = urlsplit(f"//{request.host}")
        host = parsed_host.hostname
        if not host or parsed_host.username or parsed_host.password:
            return jsonify(error="This service only accepts local requests."), 403
        parsed_host.port
        is_local_host = host.lower() == "localhost"
        if not is_local_host:
            is_local_host = ipaddress.ip_address(host).is_loopback
    except ValueError:
        return jsonify(error="This service only accepts local requests."), 403

    if not is_local_host:
        return jsonify(error="This service only accepts local requests."), 403

    if request.remote_addr:
        try:
            if not ipaddress.ip_address(request.remote_addr).is_loopback:
                return jsonify(error="This service only accepts local requests."), 403
        except ValueError:
            return jsonify(error="This service only accepts local requests."), 403

    fetch_site = request.headers.get("Sec-Fetch-Site", "").lower()
    is_api_request = request.path.startswith("/api/")
    if is_api_request and fetch_site == "cross-site":
        return jsonify(error="Cross-origin API requests are not allowed."), 403

    origin = request.headers.get("Origin")
    if origin and _origin_tuple(origin) != _origin_tuple(request.host_url):
        return jsonify(error="Cross-origin requests are not allowed."), 403

    if request.method not in ("GET", "HEAD", "OPTIONS"):
        if fetch_site == "cross-site":
            return jsonify(error="Cross-origin requests are not allowed."), 403


@app.after_request
def add_security_headers(response):
    response.headers.setdefault(
        "Content-Security-Policy",
        "default-src 'self'; img-src 'self' data: blob:; media-src 'self' blob:; "
        "script-src 'self'; style-src 'self' 'unsafe-inline'; connect-src 'self'; "
        "object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'",
    )
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "no-referrer")
    response.headers.setdefault(
        "Permissions-Policy",
        "camera=(self), microphone=(self)",
    )
    if request.path.startswith("/api/") or request.path in ("/", "/settings"):
        response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/favicon.ico")
def favicon():
    return send_from_directory(FRONTEND_DIR, "favicon.svg", mimetype="image/svg+xml")


@app.get("/settings")
def settings_page():
    return render_template("settings.html")


@app.get("/api/settings")
def read_settings():
    try:
        return jsonify(get_settings(app.config["DATABASE"]))
    except SettingsDatabaseError as error:
        return jsonify(error=str(error)), 503


@app.get("/api/profile")
def read_profile():
    try:
        return jsonify(profile=get_user_profile(app.config["DATABASE"]))
    except DatabaseConnectionError as error:
        return jsonify(error=str(error)), 503


@app.put("/api/profile")
def update_profile():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("username"), str):
        return jsonify(error="Send a profile name as text."), 400
    try:
        profile = save_user_profile(app.config["DATABASE"], data["username"])
    except ValueError as error:
        return jsonify(error=str(error)), 400
    except DatabaseConnectionError as error:
        return jsonify(error=str(error)), 503
    _record_activity(
        "profile",
        "Local profile updated" if profile else "Local profile cleared",
        "completed",
    )
    return jsonify(profile=profile)


@app.put("/api/settings")
def save_settings():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send settings as a JSON object."), 400
    try:
        settings = update_settings(app.config["DATABASE"], data)
    except ValueError as error:
        return jsonify(error=str(error)), 400
    except SettingsDatabaseError as error:
        return jsonify(error=str(error)), 503
    _record_activity("settings", "Application settings updated", "completed")
    return jsonify(settings)


@app.post("/api/settings/reset")
def reset_user_settings():
    global _last_analysis_at
    try:
        settings = reset_settings(app.config["DATABASE"])
    except SettingsDatabaseError as error:
        return jsonify(error=str(error)), 503
    with _analysis_lock:
        _last_analysis_at = None
    _record_activity("settings", "Application settings reset", "completed")
    return jsonify(settings)


@app.get("/api/history")
def read_analysis_history():
    try:
        history = get_analysis_history(app.config["DATABASE"])
    except SettingsDatabaseError as error:
        return jsonify(error=str(error)), 503
    return jsonify(history=history)


@app.get("/history")
def history_page():
    return render_template("history.html")


@app.get("/api/activities")
def read_activity_logs():
    try:
        return jsonify(activities=get_activity_logs(app.config["DATABASE"]))
    except DatabaseConnectionError:
        return jsonify(error="The activity log is unavailable."), 503


@app.get("/api/database/status")
def database_status():
    return jsonify(check_database_connection(app.config["DATABASE"]))


def _record_activity(feature_name, activity_description, status):
    try:
        log_activity(
            app.config["DATABASE"],
            feature_name,
            activity_description,
            status=status,
        )
    except (DatabaseConnectionError, ValueError):
        app.logger.warning("A local activity log entry could not be saved.")


@app.delete("/api/history")
def delete_analysis_history():
    try:
        clear_analysis_history(app.config["DATABASE"])
        clear_legacy_database_data(app.config.get("LEGACY_DATABASE"))
    except DatabaseConnectionError:
        return jsonify(error="The analysis history could not be cleared."), 503
    _record_activity("history", "Analysis history cleared", "completed")
    return jsonify(status="cleared")


@app.get("/api/health")
def health():
    vision_status = get_service_status()
    return jsonify(
        status="ok",
        stage="smart-assistant",
        database=check_database_connection(app.config["DATABASE"]),
        vision=vision_status,
        ocr=get_ocr_status(),
        object_detection={
            "status": "ready" if vision_status.get("status") == "ready" else "unavailable",
            "provider": "Ollama vision-language model",
            "mode": "image-grounded object identification",
        },
    )


def _reserve_analysis_slot(minimum_interval):
    global _last_analysis_at
    now = time.monotonic()
    with _analysis_lock:
        if _last_analysis_at is not None:
            remaining = minimum_interval - (now - _last_analysis_at)
            if remaining > 0:
                return math.ceil(remaining)
        _last_analysis_at = now
    return 0


def _decode_captured_image(data):
    image_data = data.get("image")
    if not isinstance(image_data, str):
        raise ValueError("A captured image is required.")

    match = re.fullmatch(
        r"data:image/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)",
        image_data,
    )
    if not match:
        raise ValueError("The image must be a captured JPEG, PNG, or WebP.")

    try:
        image_bytes = base64.b64decode(match.group(2), validate=True)
    except (binascii.Error, ValueError) as error:
        raise ValueError("The captured image data is invalid.") from error

    if not image_bytes or len(image_bytes) > 5 * 1024 * 1024:
        raise ValueError("The captured image is empty or exceeds 5 MB.")

    mime_signatures = {
        "jpeg": lambda content: content.startswith(b"\xff\xd8\xff"),
        "png": lambda content: content.startswith(b"\x89PNG\r\n\x1a\n"),
        "webp": lambda content: (
            len(content) >= 12
            and content.startswith(b"RIFF")
            and content[8:12] == b"WEBP"
        ),
    }
    if not mime_signatures[match.group(1)](image_bytes):
        raise ValueError("The captured image format does not match its data.")

    expected_formats = {"jpeg": "JPEG", "png": "PNG", "webp": "WEBP"}
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(BytesIO(image_bytes)) as image:
                if image.format != expected_formats[match.group(1)]:
                    raise _ImageValidationError(
                        "The image format does not match its data."
                    )
                width, height = image.size
                if (
                    width < 1
                    or height < 1
                    or width > MAX_IMAGE_DIMENSION
                    or height > MAX_IMAGE_DIMENSION
                    or width * height > MAX_IMAGE_PIXELS
                ):
                    raise _ImageValidationError(
                        "The captured image exceeds supported dimensions."
                    )
                image.load()
    except _ImageValidationError:
        raise
    except (
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
        OSError,
        SyntaxError,
        UnidentifiedImageError,
        ValueError,
    ) as error:
        raise ValueError(
            "The captured image is invalid or could not be decoded."
        ) from error
    return image_bytes


class _ImageValidationError(ValueError):
    pass


class AssistantRequestError(Exception):
    def __init__(self, message, status_code=400, retry_after=None):
        super().__init__(message)
        self.status_code = status_code
        self.retry_after = retry_after


def _prepare_assistant_request(data):
    try:
        settings = get_settings(app.config["DATABASE"])
    except SettingsDatabaseError as error:
        raise AssistantRequestError(str(error), 503) from error

    if not isinstance(data, dict):
        raise AssistantRequestError(
            "Send a JSON request with an image and a question."
        )

    if data.get("consent") is not True:
        raise AssistantRequestError(
            "Consent is required before sending an image for analysis.",
            403,
        )
    if not settings["camera_processing_enabled"]:
        raise AssistantRequestError(
            "Camera and image processing are disabled in user settings.",
            403,
        )

    analysis_type = data.get("analysis_type", "vision")
    if analysis_type not in ("vision", "object_detection", "scene_description"):
        raise AssistantRequestError(
            "Analysis type must be vision, object detection, or scene description."
        )

    question = data.get("question")
    if analysis_type == "object_detection":
        question = (
            "Identify only clearly visible objects in this image. For each object, "
            "give its name and approximate position within the image (left, center, "
            "or right). Do not estimate distance, assign confidence scores, or infer "
            "hidden details. State uncertainty and say if no objects are clearly visible."
        )
    elif analysis_type == "scene_description":
        question = (
            "Briefly describe only the clearly visible scene and objects in this image. "
            "Mention approximate image positions when useful. State uncertainty; do not "
            "infer distance, hidden details, hazards, or whether it is safe to move."
        )
    if not isinstance(question, str):
        raise AssistantRequestError("A captured image and a question are required.")

    question = question.strip()
    if not question or len(question) > 500:
        raise AssistantRequestError("Enter a question of 1 to 500 characters.")

    try:
        image_bytes = _decode_captured_image(data)
    except ValueError as error:
        raise AssistantRequestError(str(error)) from error

    history = data.get("history", [])
    if not isinstance(history, list):
        raise AssistantRequestError("Conversation history must be a list.")
    if len(history) > MAX_ASSISTANT_HISTORY_ITEMS:
        raise AssistantRequestError("Conversation history must contain at most 8 messages.")
    cleaned_history = []
    for item in history:
        if (
            not isinstance(item, dict)
            or item.get("role") not in ("user", "assistant")
            or not isinstance(item.get("content"), str)
        ):
            raise AssistantRequestError("Conversation history contains an invalid message.")
        content = item["content"].strip()
        if content:
            cleaned_history.append(
                {
                    "role": item["role"],
                    "content": content[:MAX_ASSISTANT_HISTORY_MESSAGE_LENGTH],
                }
            )
    response_language = data.get("response_language", "en")
    if not isinstance(response_language, str) or response_language not in ("en", "te", "hi"):
        raise AssistantRequestError(
            "Choose English, Telugu, or Hindi for the response language."
        )
    speech_language = data.get("speech_language", response_language)
    if not isinstance(speech_language, str) or speech_language not in ("en", "te", "hi"):
        raise AssistantRequestError("Choose English, Telugu, or Hindi for speech.")

    wait_seconds = _reserve_analysis_slot(settings["ai_analysis_interval_seconds"])
    if wait_seconds:
        raise AssistantRequestError(
            f"Please wait {wait_seconds} seconds before the next AI image analysis.",
            429,
            wait_seconds,
        )
    return {
        "settings": settings,
        "image_bytes": image_bytes,
        "question": question,
        "analysis_type": analysis_type,
        "history": cleaned_history,
        "response_language": response_language,
        "speech_language": speech_language,
    }


def _perform_assistant_request(prepared):
    try:
        with _vision_inference_lock:
            result = ask_about_image(
                prepared["image_bytes"],
                prepared["question"],
                prepared["history"],
                prepared["response_language"],
                prepared["speech_language"],
            )
    except VisionAssistantError:
        _record_activity("vision", "Image question analysis failed", "failed")
        raise
    _record_activity("vision", "Image question analysis completed", "completed")

    history_warning = None
    if prepared["settings"]["save_analysis_history"]:
        try:
            if get_settings(app.config["DATABASE"])["save_analysis_history"]:
                save_analysis_history(
                    app.config["DATABASE"],
                    prepared["analysis_type"],
                    prepared["question"],
                    result["answer"],
                )
        except (SettingsDatabaseError, ValueError) as error:
            history_warning = str(error)

    return {
        "answer": result["answer"],
        "speech_text": result["speech_text"],
        "history_warning": history_warning,
    }


def _assistant_request_error_response(error):
    response = jsonify(error=str(error))
    response.status_code = error.status_code
    if error.retry_after is not None:
        response.headers["Retry-After"] = str(error.retry_after)
    return response


@app.post("/api/assistant/ask")
def ask_assistant():
    if not _sync_request_lock.acquire(blocking=False):
        return jsonify(error="An image analysis is already running. Please wait."), 409
    try:
        try:
            prepared = _prepare_assistant_request(request.get_json(silent=True))
            return jsonify(_perform_assistant_request(prepared))
        except AssistantRequestError as error:
            return _assistant_request_error_response(error)
        except VisionAssistantError as error:
            return jsonify(error=str(error)), 503
    finally:
        _sync_request_lock.release()


def _perform_background_assistant_request(prepared):
    try:
        return _perform_assistant_request(prepared)
    except VisionAssistantError as error:
        raise AnalysisJobError(str(error)) from error


@app.post("/api/assistant/tasks")
def submit_assistant_task():
    if _analysis_jobs.is_busy():
        return jsonify(error="An image analysis is already running. Please wait."), 409

    try:
        prepared = _prepare_assistant_request(request.get_json(silent=True))
        task_id = _analysis_jobs.submit(
            lambda: _perform_background_assistant_request(prepared)
        )
    except AssistantRequestError as error:
        return _assistant_request_error_response(error)
    except RuntimeError:
        app.logger.exception("Could not start the background image analysis task")
        return jsonify(error="Image analysis could not be started. Please try again."), 503

    if task_id is None:
        return jsonify(error="An image analysis is already running. Please wait."), 409
    response = jsonify(task_id=task_id, status="pending")
    response.status_code = 202
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/api/assistant/tasks/<task_id>")
def get_assistant_task(task_id):
    task = _analysis_jobs.get(task_id)
    if task is None:
        return jsonify(error="This image analysis task is no longer available."), 404
    response = jsonify(task)
    response.headers["Cache-Control"] = "no-store"
    return response


@app.delete("/api/data")
def delete_saved_data():
    global _last_analysis_at
    if not _sync_request_lock.acquire(blocking=False):
        return jsonify(error="Wait for the current image analysis before deleting saved data."), 409
    try:
        if not _vision_inference_lock.acquire(blocking=False):
            return jsonify(error="Wait for the current image analysis before deleting saved data."), 409
        try:
            result = {}

            def clear_saved_data():
                result["settings"] = delete_all_user_data(app.config["DATABASE"])
                clear_legacy_database_data(
                    app.config.get("LEGACY_DATABASE"),
                    reset_preferences=True,
                )
                clear_answer_cache()

            try:
                if not _analysis_jobs.clear_if_idle(clear_saved_data):
                    return jsonify(
                        error="Wait for the current image analysis before deleting saved data."
                    ), 409
            except SettingsDatabaseError as error:
                return jsonify(error=str(error)), 503
            with _analysis_lock:
                _last_analysis_at = None
            return jsonify(status="deleted", settings=result["settings"])
        finally:
            _vision_inference_lock.release()
    finally:
        _sync_request_lock.release()


@app.post("/api/assistant/ocr")
def read_image_text():
    try:
        settings = get_settings(app.config["DATABASE"])
    except SettingsDatabaseError as error:
        return jsonify(error=str(error)), 503

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send a JSON request with a captured image."), 400
    if data.get("consent") is not True:
        return jsonify(error="Consent is required before sending an image for analysis."), 403
    if not settings["camera_processing_enabled"]:
        return jsonify(error="Camera and image processing are disabled in user settings."), 403

    try:
        image_bytes = _decode_captured_image(data)
    except ValueError as error:
        return jsonify(error=str(error)), 400

    language = data.get("language")
    if not isinstance(language, str) or language not in OCR_LANGUAGES:
        return jsonify(error="Choose English, Telugu, or Hindi for text recognition."), 400

    try:
        text = extract_text(image_bytes, language)
    except TextRecognitionError as error:
        _record_activity("ocr", "Text recognition failed", "failed")
        return jsonify(error=str(error)), 503
    _record_activity("ocr", "Text recognition completed", "completed")

    history_warning = None
    if settings["save_analysis_history"]:
        try:
            if get_settings(app.config["DATABASE"])["save_analysis_history"]:
                save_analysis_history(
                    app.config["DATABASE"],
                    "ocr",
                    "Read visible text",
                    text,
                )
        except (SettingsDatabaseError, ValueError) as error:
            history_warning = str(error)

    return jsonify(text=text, language=language, history_warning=history_warning)

@app.errorhandler(413)
def request_too_large(_error):
    return jsonify(error="The request is too large. Capture a smaller image."), 413


@app.errorhandler(Exception)
def handle_unexpected_error(error):
    if isinstance(error, HTTPException):
        return jsonify(error=error.name), error.code
    app.logger.error(
        "Unhandled Project SEE server error",
        exc_info=(type(error), error, error.__traceback__),
    )
    return jsonify(error="An internal server error occurred. Please try again."), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
