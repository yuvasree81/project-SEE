import base64
from collections import OrderedDict
import hashlib
import ipaddress
import json
import os
import re
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


DEFAULT_MODEL = "qwen2.5vl:3b"
MAX_HISTORY_MESSAGES = 8
MAX_HISTORY_MESSAGE_LENGTH = 1000
OLLAMA_TIMEOUT_SECONDS = 120
ANSWER_CACHE_SECONDS = 60
ANSWER_CACHE_MAX_ENTRIES = 8
SUPPORTED_RESPONSE_LANGUAGES = {"en": "English", "te": "Telugu", "hi": "Hindi"}
_ANSWER_CACHE = OrderedDict()
_ANSWER_CACHE_LOCK = threading.Lock()

SYSTEM_PROMPT = """You are the visual question-answering component of Project SEE,
an indoor-first assistive prototype. Answer only from visible evidence in the
provided current image and the short conversation about that same image.
Answer in English, briefly and factually. Be explicit when something is unclear,
too small, hidden, or unreadable. Never guess an object, text, distance, hazard,
or scene detail.
For location questions, describe approximate position within the image (for
example, image-left, center, or image-right); do not imply physical distance or
that an area is safe to walk through. For OCR requests, quote only text that is
legible and say when it cannot be read. Never give road-crossing instructions
or claim that a path is safe. You cannot reliably detect every obstacle."""

TRANSLATION_PROMPT = """Translate the supplied assistant answer faithfully into
the requested language. Preserve its meaning, uncertainty, limitations, names,
and numbers. Do not add, remove, or infer information. Do not translate any
safety warning, caution, refusal, or movement instruction; keep such sentences
verbatim in English. Return only the translation, without commentary."""


class VisionAssistantError(Exception):
    """Raised when the configured local vision service cannot answer."""


def _configuration():
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
    model = os.environ.get("OLLAMA_MODEL", DEFAULT_MODEL).strip()
    parsed = urlsplit(base_url)

    if parsed.scheme != "http" or not parsed.hostname or parsed.username or parsed.password:
        raise VisionAssistantError(
            "The Ollama address must be a local HTTP address such as "
            "http://127.0.0.1:11434."
        )

    try:
        try:
            host_address = ipaddress.ip_address(parsed.hostname)
        except ValueError:
            host_address = None
        if host_address is None and parsed.hostname.lower() != "localhost":
            raise VisionAssistantError(
                "For privacy, Project SEE only sends images to a model running "
                "on this device. Remote model addresses are blocked."
            )
        if host_address is not None and not host_address.is_loopback:
            raise VisionAssistantError(
                "For privacy, Project SEE only sends images to a model running "
                "on this device. Remote model addresses are blocked."
            )
        _ = parsed.port
    except VisionAssistantError:
        raise
    except ValueError as error:
        raise VisionAssistantError(
            "The configured local Ollama service address is invalid."
        ) from error

    if parsed.path not in ("", "/") or parsed.query or parsed.fragment:
        raise VisionAssistantError("OLLAMA_BASE_URL must contain only the local server address.")
    if not model or len(model) > 120:
        raise VisionAssistantError("Set OLLAMA_MODEL to a valid local vision model name.")

    return base_url, model


def _keep_alive():
    value = os.environ.get("OLLAMA_KEEP_ALIVE", "5m").strip()
    if not re.fullmatch(r"(?:-1|0|\d+(?:\.\d+)?(?:ms|s|m|h))", value):
        raise VisionAssistantError(
            "OLLAMA_KEEP_ALIVE must be a duration such as 5m, 0, or -1."
        )
    return value


def _request_timeout(deadline=None):
    try:
        timeout = int(os.environ.get("OLLAMA_TIMEOUT_SECONDS", OLLAMA_TIMEOUT_SECONDS))
    except (TypeError, ValueError) as error:
        raise VisionAssistantError(
            "OLLAMA_TIMEOUT_SECONDS must be an integer from 1 to 120."
        ) from error
    if not 1 <= timeout <= 120:
        raise VisionAssistantError(
            "OLLAMA_TIMEOUT_SECONDS must be an integer from 1 to 120."
        )
    if deadline is None:
        return timeout
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise VisionAssistantError(
            "Local vision analysis timed out. Please try again."
        )
    return min(timeout, max(0.1, remaining))


def _answer_cache_key(
    image_bytes,
    question,
    history,
    response_language,
    speech_language,
    base_url,
    model,
):
    key_data = {
        "image_sha256": hashlib.sha256(image_bytes).hexdigest(),
        "question": question,
        "history": history,
        "response_language": response_language,
        "speech_language": speech_language,
        "base_url": base_url,
        "model": model,
    }
    encoded = json.dumps(
        key_data,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _get_cached_answer(key):
    now = time.monotonic()
    with _ANSWER_CACHE_LOCK:
        expired = [
            cache_key
            for cache_key, (expires_at, _) in _ANSWER_CACHE.items()
            if expires_at <= now
        ]
        for cache_key in expired:
            del _ANSWER_CACHE[cache_key]
        cached = _ANSWER_CACHE.get(key)
        if cached is None:
            return None
        _ANSWER_CACHE.move_to_end(key)
        return dict(cached[1])


def _cache_answer(key, result):
    with _ANSWER_CACHE_LOCK:
        _ANSWER_CACHE[key] = (time.monotonic() + ANSWER_CACHE_SECONDS, dict(result))
        _ANSWER_CACHE.move_to_end(key)
        while len(_ANSWER_CACHE) > ANSWER_CACHE_MAX_ENTRIES:
            _ANSWER_CACHE.popitem(last=False)


def clear_answer_cache():
    with _ANSWER_CACHE_LOCK:
        _ANSWER_CACHE.clear()


def _request_json(url, payload=None, timeout=5):
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = Request(url, data=body, headers=headers)

    class NoRedirectHandler(HTTPRedirectHandler):
        def redirect_request(self, request, file_pointer, code, message, headers, new_url):
            return None

    try:
        opener = build_opener(ProxyHandler({}), NoRedirectHandler)
        with opener.open(req, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        if error.code == 404:
            model = os.environ.get("OLLAMA_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
            raise VisionAssistantError(
                f"The local vision model may not be installed. In PowerShell, "
                f"run: ollama pull {model}"
            ) from error
        raise VisionAssistantError(
            f"The local vision service returned an error (HTTP {error.code})."
        ) from error
    except (URLError, TimeoutError, OSError) as error:
        if isinstance(error, TimeoutError) or isinstance(
            getattr(error, "reason", None),
            TimeoutError,
        ):
            raise VisionAssistantError(
                "The local vision service timed out. Please try again."
            ) from error
        raise VisionAssistantError(
            "The local Ollama service is unavailable. Start Ollama and try again."
        ) from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise VisionAssistantError(
            "The local vision service returned an invalid response."
        ) from error


def get_service_status():
    try:
        base_url, model = _configuration()
        response = _request_json(f"{base_url}/api/tags")
        if not isinstance(response, dict) or not isinstance(response.get("models"), list):
            raise VisionAssistantError(
                "The local Ollama service returned an invalid model list."
            )
        available_models = {
            entry.get("name")
            for entry in response.get("models", [])
            if isinstance(entry, dict) and isinstance(entry.get("name"), str)
        }
        installed = model in available_models
        if not installed:
            return {
                "provider": "Ollama (local)",
                "model": model,
                "status": "model-not-installed",
                "image_processing": "on-device-only",
                "message": (
                    f"Model {model} is not installed. In PowerShell, run: "
                    f"ollama pull {model}"
                ),
            }
        return {
            "provider": "Ollama (local)",
            "model": model,
            "status": "ready",
            "image_processing": "on-device-only",
        }
    except VisionAssistantError as error:
        return {
            "provider": "Ollama (local)",
            "model": os.environ.get("OLLAMA_MODEL", DEFAULT_MODEL),
            "status": "unavailable",
            "image_processing": "on-device-only",
            "message": str(error),
        }


def _clean_history(history):
    cleaned = []
    for item in history:
        if not isinstance(item, dict):
            continue
        role = item.get("role")
        content = item.get("content")
        if role not in ("user", "assistant") or not isinstance(content, str):
            continue
        content = content.strip()
        if content:
            cleaned.append(
                {"role": role, "content": content[:MAX_HISTORY_MESSAGE_LENGTH]}
            )
    return cleaned[-MAX_HISTORY_MESSAGES:]


def translate_text(text, target_language, deadline=None):
    if not isinstance(target_language, str):
        raise VisionAssistantError("Choose English, Telugu, or Hindi for the response language.")
    language_name = SUPPORTED_RESPONSE_LANGUAGES.get(target_language)
    if language_name is None:
        raise VisionAssistantError("Choose English, Telugu, or Hindi for the response language.")
    if target_language == "en":
        return text

    base_url, model = _configuration()
    response = _request_json(
        f"{base_url}/api/chat",
        {
            "model": model,
            "keep_alive": _keep_alive(),
            "messages": [
                {"role": "system", "content": TRANSLATION_PROMPT},
                {
                    "role": "user",
                    "content": f"Translate this answer into {language_name}:\n\n{text}",
                },
            ],
            "stream": False,
            "options": {"temperature": 0.1},
        },
        timeout=_request_timeout(deadline),
    )
    message = response.get("message") if isinstance(response, dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    translated = content.strip() if isinstance(content, str) else ""
    if not translated:
        raise VisionAssistantError(
            "The local translation model returned no translation. Please try again."
        )
    return translated[:4000]


def ask_about_image(
    image_bytes,
    question,
    history,
    response_language="en",
    speech_language=None,
):
    speech_language = speech_language or response_language
    if (
        not isinstance(response_language, str)
        or response_language not in SUPPORTED_RESPONSE_LANGUAGES
        or not isinstance(speech_language, str)
        or speech_language not in SUPPORTED_RESPONSE_LANGUAGES
    ):
        raise VisionAssistantError("Choose English, Telugu, or Hindi for response and speech.")
    base_url, model = _configuration()
    cleaned_history = _clean_history(history)
    cache_key = _answer_cache_key(
        image_bytes,
        question,
        cleaned_history,
        response_language,
        speech_language,
        base_url,
        model,
    )
    cached_result = _get_cached_answer(cache_key)
    if cached_result is not None:
        return cached_result

    deadline = time.monotonic() + _request_timeout()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(cleaned_history)
    messages.append(
        {
            "role": "user",
            "content": question,
            "images": [base64.b64encode(image_bytes).decode("ascii")],
        }
    )

    response = _request_json(
        f"{base_url}/api/chat",
        {
            "model": model,
            "keep_alive": _keep_alive(),
            "messages": messages,
            "stream": False,
            "options": {"temperature": 0.1},
        },
        timeout=_request_timeout(deadline),
    )
    message = response.get("message") if isinstance(response, dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    answer = content.strip() if isinstance(content, str) else ""
    if not answer:
        raise VisionAssistantError(
            "The vision model returned no answer. Please try asking again."
        )
    original_answer = answer[:4000]
    translated_answer = translate_text(original_answer, response_language, deadline)
    speech_text = (
        translated_answer
        if speech_language == response_language
        else translate_text(original_answer, speech_language, deadline)
    )
    result = {"answer": translated_answer, "speech_text": speech_text}
    _cache_answer(cache_key, result)
    return result
