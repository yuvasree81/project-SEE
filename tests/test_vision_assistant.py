import base64
import os
import unittest
from urllib.error import URLError
from unittest.mock import Mock, patch

from backend.vision_assistant import (
    VisionAssistantError,
    _clean_history,
    _request_timeout,
    _request_json,
    ask_about_image,
    get_service_status,
)


class VisionAssistantTests(unittest.TestCase):
    def test_missing_vision_model_status_includes_local_install_command(self):
        with patch(
            "backend.vision_assistant._request_json",
            return_value={"models": [{"name": "another-model:latest"}]},
        ):
            status = get_service_status()

        self.assertEqual(status["status"], "model-not-installed")
        self.assertIn("ollama pull qwen2.5vl:3b", status["message"])

    def test_remote_ollama_host_is_rejected(self):
        with patch.dict(os.environ, {"OLLAMA_BASE_URL": "http://example.com:11434"}):
            with self.assertRaisesRegex(VisionAssistantError, "Remote model addresses"):
                ask_about_image(b"image", "Describe the image.", [])

    def test_local_vision_request_includes_image_and_recent_context(self):
        image_bytes = b"captured-image"
        history = [
            {"role": "system", "content": "Do not forward system messages."},
            {"role": "user", "content": "Where is the chair?"},
            {"role": "assistant", "content": "It appears on image-left."},
            {"role": "user", "content": "Is it near a table?"},
        ]
        expected_answer = "A table is visible beside it."

        with patch.dict(
            os.environ,
            {
                "OLLAMA_BASE_URL": "http://127.0.0.1:11434",
                "OLLAMA_MODEL": "test-vision:tag",
            },
        ), patch(
            "backend.vision_assistant._request_json",
            return_value={"message": {"content": expected_answer}},
        ) as request:
            answer = ask_about_image(image_bytes, "Describe their position.", history)

        self.assertEqual(
            answer,
            {"answer": expected_answer, "speech_text": expected_answer},
        )
        payload = request.call_args.args[1]
        self.assertEqual(payload["model"], "test-vision:tag")
        self.assertEqual(payload["messages"][-1]["content"], "Describe their position.")
        self.assertEqual(
            payload["messages"][-1]["images"],
            [base64.b64encode(image_bytes).decode("ascii")],
        )
        self.assertNotIn("system", [item["role"] for item in payload["messages"][1:]])

    def test_ollama_keep_alive_and_timeout_are_configurable(self):
        with patch.dict(
            os.environ,
            {
                "OLLAMA_KEEP_ALIVE": "10m",
                "OLLAMA_TIMEOUT_SECONDS": "25",
            },
        ), patch(
            "backend.vision_assistant._request_json",
            return_value={"message": {"content": "A table is visible."}},
        ) as request:
            ask_about_image(b"keep-alive-test-image", "What is visible?", [])

        self.assertEqual(request.call_args.args[1]["keep_alive"], "10m")
        self.assertAlmostEqual(request.call_args.kwargs["timeout"], 25, places=1)

    def test_exact_repeat_analysis_uses_short_lived_answer_cache(self):
        image_bytes = b"bounded-answer-cache-test-image"
        question = "What objects are visible in this cache test?"
        with patch(
            "backend.vision_assistant._request_json",
            return_value={"message": {"content": "A chair is visible."}},
        ) as request:
            first = ask_about_image(image_bytes, question, [])
            second = ask_about_image(image_bytes, question, [])

        self.assertEqual(first, second)
        request.assert_called_once()

    def test_invalid_keep_alive_is_reported(self):
        with patch.dict(os.environ, {"OLLAMA_KEEP_ALIVE": "forever-ish"}):
            with self.assertRaisesRegex(VisionAssistantError, "OLLAMA_KEEP_ALIVE"):
                ask_about_image(b"invalid-keep-alive-test", "Describe this.", [])

    def test_model_timeout_is_reported_explicitly(self):
        opener = Mock()
        opener.open.side_effect = URLError(TimeoutError("timed out"))
        with patch("backend.vision_assistant.build_opener", return_value=opener):
            with self.assertRaisesRegex(VisionAssistantError, "timed out"):
                _request_json("http://127.0.0.1:11434/api/chat")

    def test_timeout_limit_is_validated(self):
        with patch.dict(os.environ, {"OLLAMA_TIMEOUT_SECONDS": "121"}):
            with self.assertRaisesRegex(VisionAssistantError, "1 to 120"):
                _request_timeout()

    def test_non_english_response_uses_local_translation_for_display_and_speech(self):
        responses = [
            {"message": {"content": "A chair is on the left."}},
            {"message": {"content": "ఒక కుర్చీ ఎడమ వైపున ఉంది."}},
            {"message": {"content": "एक कुर्सी बाईं ओर है।"}},
        ]
        with patch(
            "backend.vision_assistant._request_json",
            side_effect=responses,
        ) as request:
            result = ask_about_image(
                b"image",
                "Where is the chair?",
                [],
                response_language="te",
                speech_language="hi",
            )

        self.assertEqual(
            result,
            {
                "answer": "ఒక కుర్చీ ఎడమ వైపున ఉంది.",
                "speech_text": "एक कुर्सी बाईं ओर है।",
            },
        )
        self.assertEqual(request.call_count, 3)
        translation_request = request.call_args_list[1].args[1]
        self.assertIn("Telugu", translation_request["messages"][-1]["content"])

    def test_history_is_limited_to_eight_safe_messages(self):
        history = [
            {"role": "user", "content": f"Message {number}"}
            for number in range(10)
        ]
        cleaned = _clean_history(history)

        self.assertEqual(len(cleaned), 8)
        self.assertEqual(cleaned[0]["content"], "Message 2")
        self.assertEqual(cleaned[-1]["content"], "Message 9")


if __name__ == "__main__":
    unittest.main()
