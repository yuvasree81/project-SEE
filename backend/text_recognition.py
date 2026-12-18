import os
from pathlib import Path
import shutil
import subprocess


OCR_LANGUAGES = {
    "en": ("eng", "English"),
    "te": ("tel", "Telugu"),
    "hi": ("hin", "Hindi"),
}
TESSERACT_TIMEOUT_SECONDS = 30


class TextRecognitionError(Exception):
    """Raised when local Tesseract OCR cannot process the selected language."""


def _tesseract_command():
    configured = os.environ.get("TESSERACT_CMD")
    if configured:
        return configured

    discovered = shutil.which("tesseract")
    if discovered:
        return discovered

    if os.name == "nt":
        for candidate in (
            Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
            / "Tesseract-OCR"
            / "tesseract.exe",
            Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
            / "Tesseract-OCR"
            / "tesseract.exe",
        ):
            if candidate.is_file():
                return str(candidate)
    return "tesseract"


def get_installed_languages():
    try:
        result = subprocess.run(
            [_tesseract_command(), "--list-langs"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except FileNotFoundError as error:
        raise TextRecognitionError(
            "Tesseract OCR is not installed or is not available on PATH."
        ) from error
    except subprocess.TimeoutExpired as error:
        raise TextRecognitionError("Tesseract did not respond in time.") from error
    except OSError as error:
        raise TextRecognitionError("Tesseract could not be started.") from error

    if result.returncode != 0:
        raise TextRecognitionError("Tesseract could not list its installed language data.")

    lines = result.stdout.splitlines()
    return {line.strip() for line in lines[1:] if line.strip()}


def get_service_status():
    try:
        installed = get_installed_languages()
    except TextRecognitionError as error:
        return {
            "status": "unavailable",
            "supported_languages": [],
            "message": str(error),
        }

    available = [
        {"code": code, "name": label, "engine_code": engine_code}
        for code, (engine_code, label) in OCR_LANGUAGES.items()
        if engine_code in installed
    ]
    message = None
    if not available:
        message = (
            "Tesseract OCR is installed, but none of the supported language "
            "data (eng, tel, hin) is available. Install the required trained data."
        )
    return {
        "status": "ready" if available else "language-data-missing",
        "supported_languages": available,
        "message": message,
    }


def extract_text(image_bytes, language):
    selected = OCR_LANGUAGES.get(language)
    if selected is None:
        raise TextRecognitionError("Choose English, Telugu, or Hindi for text recognition.")

    engine_language, label = selected
    if engine_language not in get_installed_languages():
        raise TextRecognitionError(
            f"Tesseract does not have {label} language data installed. "
            f"Install the '{engine_language}' trained data and try again."
        )

    try:
        result = subprocess.run(
            [_tesseract_command(), "stdin", "stdout", "-l", engine_language],
            input=image_bytes,
            capture_output=True,
            timeout=TESSERACT_TIMEOUT_SECONDS,
            check=False,
        )
    except FileNotFoundError as error:
        raise TextRecognitionError(
            "Tesseract OCR is not installed or is not available on PATH."
        ) from error
    except subprocess.TimeoutExpired as error:
        raise TextRecognitionError("Text recognition timed out. Try a smaller image.") from error
    except OSError as error:
        raise TextRecognitionError("Tesseract could not process the captured image.") from error

    if result.returncode != 0:
        raise TextRecognitionError("Tesseract could not read text from this image.")

    return result.stdout.decode("utf-8", errors="replace").strip().strip("\f").strip()
