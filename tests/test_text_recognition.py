import subprocess
import unittest
import os
from unittest.mock import patch

from backend.text_recognition import (
    TextRecognitionError,
    _tesseract_command,
    extract_text,
    get_service_status,
)


class TextRecognitionTests(unittest.TestCase):
    def test_explicit_tesseract_path_takes_precedence(self):
        executable = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        with patch.dict(os.environ, {"TESSERACT_CMD": executable}):
            self.assertEqual(_tesseract_command(), executable)

    def test_tesseract_is_discovered_from_path(self):
        with patch.dict(os.environ, {"TESSERACT_CMD": ""}), patch(
            "backend.text_recognition.shutil.which",
            return_value=r"C:\Tools\tesseract.exe",
        ):
            self.assertEqual(_tesseract_command(), r"C:\Tools\tesseract.exe")

    def test_service_status_reports_installed_languages(self):
        language_result = subprocess.CompletedProcess(
            args=["tesseract", "--list-langs"],
            returncode=0,
            stdout="List of available languages:\neng\ntel\n",
            stderr="",
        )
        with patch(
            "backend.text_recognition.subprocess.run",
            return_value=language_result,
        ):
            status = get_service_status()

        self.assertEqual(status["status"], "ready")
        self.assertEqual(
            [language["code"] for language in status["supported_languages"]],
            ["en", "te"],
        )

    def test_selected_tesseract_language_is_used_for_ocr(self):
        language_result = subprocess.CompletedProcess(
            args=["tesseract", "--list-langs"],
            returncode=0,
            stdout="List of available languages:\neng\ntel\n",
            stderr="",
        )
        ocr_result = subprocess.CompletedProcess(
            args=["tesseract", "stdin", "stdout", "-l", "tel"],
            returncode=0,
            stdout="తెలుగు వచనం\f".encode("utf-8"),
            stderr=b"",
        )
        with patch(
            "backend.text_recognition.subprocess.run",
            side_effect=[language_result, ocr_result],
        ) as run:
            text = extract_text(b"captured-image", "te")

        self.assertEqual(text, "తెలుగు వచనం")
        self.assertEqual(run.call_args.args[0][-2:], ["-l", "tel"])
        self.assertEqual(run.call_args.kwargs["input"], b"captured-image")

    def test_missing_requested_language_data_fails_explicitly(self):
        language_result = subprocess.CompletedProcess(
            args=["tesseract", "--list-langs"],
            returncode=0,
            stdout="List of available languages:\neng\n",
            stderr="",
        )
        with patch(
            "backend.text_recognition.subprocess.run",
            return_value=language_result,
        ), self.assertRaisesRegex(TextRecognitionError, "hin"):
            extract_text(b"captured-image", "hi")

    def test_unknown_language_is_rejected(self):
        with self.assertRaisesRegex(TextRecognitionError, "English, Telugu, or Hindi"):
            extract_text(b"captured-image", "fr")


if __name__ == "__main__":
    unittest.main()
