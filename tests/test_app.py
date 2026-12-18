import base64
import os
import sqlite3
import tempfile
import threading
import time
import unittest
from io import BytesIO
from unittest.mock import patch

import app as app_module
from app import app
from PIL import Image

from backend.user_settings import initialize_database, save_analysis_history
from database import dispose_database
from backend.vision_assistant import VisionAssistantError
from backend.text_recognition import TextRecognitionError


def make_image(image_format="PNG", size=(1, 1)):
    image = Image.new("RGB", size, color=(20, 40, 60))
    buffer = BytesIO()
    image.save(buffer, format=image_format)
    return buffer.getvalue()


PNG_IMAGE = make_image()
PNG_DATA_URL = "data:image/png;base64," + base64.b64encode(PNG_IMAGE).decode("ascii")


class ApplicationTests(unittest.TestCase):
    def setUp(self):
        self.original_database = app.config["DATABASE"]
        self.original_legacy_database = app.config["LEGACY_DATABASE"]
        self.temp_directory = tempfile.TemporaryDirectory()
        app.config["DATABASE"] = os.path.join(self.temp_directory.name, "test.sqlite3")
        app.config["LEGACY_DATABASE"] = os.path.join(
            self.temp_directory.name,
            "legacy.sqlite3",
        )
        initialize_database(app.config["DATABASE"])
        app_module._last_analysis_at = None
        self.client = app.test_client()
        self.addCleanup(self.restore_database)

    def restore_database(self):
        dispose_database(app.config["DATABASE"])
        app.config["DATABASE"] = self.original_database
        app.config["LEGACY_DATABASE"] = self.original_legacy_database
        app_module._last_analysis_at = None
        self.temp_directory.cleanup()

    def test_homepage_is_served(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Important safety information", response.data)
        self.assertIn(b'class="app-sidebar"', response.data)
        self.assertIn(b'href="#camera-panel"', response.data)
        self.assertIn(b'href="#speech-panel"', response.data)
        self.assertIn(b'id="vision-service"', response.data)
        self.assertIn(b"Local object identification", response.data)
        self.assertIn(b"Identify visible objects", response.data)
        self.assertIn("default-src 'self'", response.headers["Content-Security-Policy"])
        self.assertIn("microphone=(self)", response.headers["Permissions-Policy"])
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        response.close()

    def test_frontend_assets_are_served_with_correct_mime_types(self):
        for path, expected_mime_types in (
            ("/assets/style.css", {"text/css"}),
            ("/assets/script.js", {"text/javascript", "application/javascript"}),
            ("/favicon.ico", {"image/svg+xml"}),
        ):
            response = self.client.get(path)
            try:
                self.assertEqual(response.status_code, 200)
                self.assertIn(response.mimetype, expected_mime_types)
            finally:
                response.close()

    def test_settings_page_is_served(self):
        response = self.client.get("/settings")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Personalized settings", response.data)
        response.close()

    def test_analysis_history_page_is_served(self):
        response = self.client.get("/history")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Saved analysis records", response.data)
        response.close()

    def test_settings_are_saved_validated_and_reset(self):
        response = self.client.get("/api/settings")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.get_json()["save_analysis_history"])
        self.assertTrue(response.get_json()["camera_processing_enabled"])

        response = self.client.put(
            "/api/settings",
            json={
                "speech_language": "te",
                "speech_rate": 1.4,
                "automatic_speech_output": False,
                "object_detection_confidence": 0.65,
                "capture_max_dimension": 720,
                "save_analysis_history": True,
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["speech_language"], "te")
        self.assertEqual(response.get_json()["speech_rate"], 1.4)
        self.assertEqual(response.get_json()["object_detection_confidence"], 0.65)
        self.assertEqual(response.get_json()["capture_max_dimension"], 720)
        self.assertFalse(response.get_json()["automatic_speech_output"])
        self.assertTrue(response.get_json()["save_analysis_history"])

        response = self.client.put("/api/settings", json={"speech_rate": 3})
        self.assertEqual(response.status_code, 400)
        response = self.client.put(
            "/api/settings",
            json={"object_detection_confidence": 0.555},
        )
        self.assertEqual(response.status_code, 400)
        response = self.client.put(
            "/api/settings",
            json={"capture_max_dimension": 500},
        )
        self.assertEqual(response.status_code, 400)

        response = self.client.post("/api/settings/reset")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["speech_language"], "en")
        self.assertEqual(response.get_json()["capture_max_dimension"], 1280)
        self.assertTrue(response.get_json()["automatic_speech_output"])
        self.assertFalse(response.get_json()["save_analysis_history"])

    def test_api_responses_are_not_cached(self):
        response = self.client.get("/api/settings")

        self.assertEqual(response.headers["Cache-Control"], "no-store")

    def test_non_local_hosts_and_cross_origin_api_requests_are_rejected(self):
        response = self.client.get("/", headers={"Host": "attacker.example"})
        self.assertEqual(response.status_code, 403)

        response = self.client.get(
            "/api/history",
            headers={
                "Origin": "https://attacker.example",
                "Sec-Fetch-Site": "cross-site",
            },
        )
        self.assertEqual(response.status_code, 403)

        response = self.client.put(
            "/api/settings",
            json={"speech_language": "te"},
            headers={
                "Origin": "https://attacker.example",
                "Sec-Fetch-Site": "cross-site",
            },
        )
        self.assertEqual(response.status_code, 403)

    def test_same_origin_settings_request_is_allowed(self):
        response = self.client.put(
            "/api/settings",
            json={"speech_language": "te"},
            headers={
                "Origin": "http://localhost",
                "Sec-Fetch-Site": "same-origin",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["speech_language"], "te")

    def test_non_loopback_client_is_rejected(self):
        response = self.client.get(
            "/api/settings",
            environ_base={"REMOTE_ADDR": "192.0.2.10"},
        )

        self.assertEqual(response.status_code, 403)

    def test_unexpected_error_does_not_expose_internal_details(self):
        with patch("app.get_settings", side_effect=RuntimeError("C:\\private\\secret")):
            response = self.client.get("/api/settings")

        self.assertEqual(response.status_code, 500)
        self.assertNotIn("C:\\private\\secret", response.get_data(as_text=True))

    def test_health_reports_vision_service_status(self):
        with patch("app.get_service_status", return_value={"status": "ready"}), patch(
            "app.get_ocr_status", return_value={"status": "ready"}
        ):
            response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["stage"], "smart-assistant")
        self.assertEqual(response.get_json()["vision"], {"status": "ready"})
        self.assertEqual(response.get_json()["database"]["status"], "connected")
        self.assertEqual(response.get_json()["object_detection"]["status"], "ready")

    def test_database_status_endpoint_runs_real_connection_check(self):
        response = self.client.get("/api/database/status")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "connected")

    def test_image_question_uses_vision_service(self):
        result = {
            "answer": "A chair is visible on the left.",
            "speech_text": "A chair is visible on the left.",
        }
        with patch("app.ask_about_image", return_value=result) as ask:
            response = self.client.post(
                "/api/assistant/ask",
                json={
                    "image": PNG_DATA_URL,
                    "question": "Where is the chair?",
                    "history": [{"role": "user", "content": "Describe this room."}],
                    "consent": True,
                    "response_language": "en",
                    "speech_language": "en",
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            {**result, "history_warning": None},
        )
        ask.assert_called_once_with(
            PNG_IMAGE,
            "Where is the chair?",
            [{"role": "user", "content": "Describe this room."}],
            "en",
            "en",
        )

    def test_object_and_scene_analysis_use_ollama_and_store_typed_history(self):
        self.client.put("/api/settings", json={"save_analysis_history": True})
        answers = [
            {"answer": "A chair is visible on image-left.", "speech_text": "A chair is visible on image-left."},
            {"answer": "A small room with a table.", "speech_text": "A small room with a table."},
        ]
        with patch("app.ask_about_image", side_effect=answers) as ask:
            for analysis_type in ("object_detection", "scene_description"):
                response = self.client.post(
                    "/api/assistant/ask",
                    json={
                        "image": PNG_DATA_URL,
                        "question": "Client text is not used for a preset analysis.",
                        "analysis_type": analysis_type,
                        "consent": True,
                    },
                )
                self.assertEqual(response.status_code, 200)

        calls = ask.call_args_list
        self.assertIn("approximate position within the image", calls[0].args[1])
        self.assertIn("Do not estimate distance", calls[0].args[1])
        self.assertIn("confidence scores", calls[0].args[1])
        self.assertIn("Briefly describe", calls[1].args[1])
        history = self.client.get("/api/history").get_json()["history"]
        self.assertEqual(
            {entry["analysis_type"] for entry in history},
            {"object_detection", "scene_description"},
        )
        self.assertEqual(
            {entry["result_summary"] for entry in history},
            {"A chair is visible on image-left.", "A small room with a table."},
        )

    def test_local_profile_api_links_future_analysis_and_can_be_cleared(self):
        self.assertIsNone(self.client.get("/api/profile").get_json()["profile"])
        invalid = self.client.put("/api/profile", json={"username": []})
        self.assertEqual(invalid.status_code, 400)
        response = self.client.put("/api/profile", json={"username": "local-reader"})
        self.assertEqual(response.status_code, 200)
        profile = response.get_json()["profile"]
        self.assertEqual(profile["username"], "local-reader")

        self.client.put("/api/settings", json={"save_analysis_history": True})
        with patch(
            "app.ask_about_image",
            return_value={"answer": "A chair.", "speech_text": "A chair."},
        ):
            analysis = self.client.post(
                "/api/assistant/ask",
                json={
                    "image": PNG_DATA_URL,
                    "question": "What is visible?",
                    "consent": True,
                },
            )
        self.assertEqual(analysis.status_code, 200)
        history = self.client.get("/api/history").get_json()["history"]
        self.assertEqual(history[0]["user_id"], profile["user_id"])

        response = self.client.put("/api/profile", json={"username": ""})
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.get_json()["profile"])
        self.assertEqual(
            len(self.client.get("/api/history").get_json()["history"]),
            1,
        )

    def test_async_analysis_runs_in_background_and_rejects_parallel_jobs(self):
        started = threading.Event()
        release = threading.Event()
        result = {
            "answer": "A chair is visible.",
            "speech_text": "A chair is visible.",
            "history_warning": None,
        }

        def wait_for_release(*_args):
            started.set()
            if not release.wait(2):
                raise TimeoutError("Test worker was not released.")
            return {"answer": result["answer"], "speech_text": result["speech_text"]}

        payload = {
            "image": PNG_DATA_URL,
            "question": "What is visible?",
            "consent": True,
        }
        with patch("app.ask_about_image", side_effect=wait_for_release):
            try:
                submitted = self.client.post("/api/assistant/tasks", json=payload)
                self.assertEqual(submitted.status_code, 202)
                task_id = submitted.get_json()["task_id"]
                self.assertTrue(started.wait(1))

                duplicate = self.client.post("/api/assistant/tasks", json=payload)
                self.assertEqual(duplicate.status_code, 409)
                deletion = self.client.delete("/api/data")
                self.assertEqual(deletion.status_code, 409)
                with patch("app.get_service_status", return_value={"status": "ready"}), patch(
                    "app.get_ocr_status",
                    return_value={"status": "ready"},
                ):
                    health = self.client.get("/api/health")
                self.assertEqual(health.status_code, 200)

                release.set()
                deadline = time.monotonic() + 2
                task = None
                while time.monotonic() < deadline:
                    task = self.client.get(f"/api/assistant/tasks/{task_id}").get_json()
                    if task["status"] in ("completed", "failed"):
                        break
                    time.sleep(0.01)
                self.assertEqual(task["status"], "completed")
                self.assertEqual(task["result"], result)
            finally:
                release.set()

    def test_uploaded_image_must_decode_and_fit_dimension_limits(self):
        malformed = b"\x89PNG\r\n\x1a\nnot-a-valid-image"
        response = self.client.post(
            "/api/assistant/ocr",
            json={
                "image": "data:image/png;base64,"
                + base64.b64encode(malformed).decode("ascii"),
                "language": "en",
                "consent": True,
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("invalid", response.get_json()["error"].lower())

        oversized = make_image(size=(4097, 1))
        response = self.client.post(
            "/api/assistant/ocr",
            json={
                "image": "data:image/png;base64,"
                + base64.b64encode(oversized).decode("ascii"),
                "language": "en",
                "consent": True,
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("dimensions", response.get_json()["error"].lower())

    def test_declared_image_format_must_match_decoded_content(self):
        response = self.client.post(
            "/api/assistant/ocr",
            json={
                "image": "data:image/jpeg;base64,"
                + base64.b64encode(PNG_IMAGE).decode("ascii"),
                "language": "en",
                "consent": True,
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("format", response.get_json()["error"].lower())

    def test_assistant_history_is_bounded_and_validated(self):
        response = self.client.post(
            "/api/assistant/ask",
            json={
                "image": PNG_DATA_URL,
                "question": "Describe this.",
                "history": [{"role": "user", "content": "previous"}] * 9,
                "consent": True,
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("at most 8", response.get_json()["error"])

    def test_delete_saved_data_resets_preferences_and_removes_history(self):
        self.client.put(
            "/api/settings",
            json={"speech_language": "te", "save_analysis_history": True},
        )
        save_analysis_history(
            app.config["DATABASE"],
            "vision",
            "What is visible?",
            "A chair.",
        )
        with patch("app.clear_answer_cache") as clear_cache:
            response = self.client.delete("/api/data")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "deleted")
        self.assertEqual(response.get_json()["settings"]["speech_language"], "en")
        self.assertFalse(response.get_json()["settings"]["save_analysis_history"])
        self.assertEqual(self.client.get("/api/history").get_json()["history"], [])
        clear_cache.assert_called_once()

    def test_async_model_error_is_available_from_task_status(self):
        with patch(
            "app.ask_about_image",
            side_effect=VisionAssistantError("Start Ollama and try again."),
        ):
            submitted = self.client.post(
                "/api/assistant/tasks",
                json={
                    "image": PNG_DATA_URL,
                    "question": "What is visible?",
                    "consent": True,
                },
            )
            self.assertEqual(submitted.status_code, 202)
            task_id = submitted.get_json()["task_id"]
            deadline = time.monotonic() + 2
            task = None
            while time.monotonic() < deadline:
                task = self.client.get(f"/api/assistant/tasks/{task_id}").get_json()
                if task["status"] in ("completed", "failed"):
                    break
                time.sleep(0.01)

        self.assertEqual(task["status"], "failed")
        self.assertEqual(task["error"], "Start Ollama and try again.")

    def test_image_question_rejects_non_image_payload(self):
        response = self.client.post(
            "/api/assistant/ask",
            json={"image": "not an image", "question": "What is this?", "consent": True},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("image", response.get_json()["error"].lower())

    def test_local_model_error_is_reported_to_client(self):
        with patch(
            "app.ask_about_image",
            side_effect=VisionAssistantError("Start Ollama and try again."),
        ):
            response = self.client.post(
                "/api/assistant/ask",
                json={
                    "image": PNG_DATA_URL,
                    "question": "What is in this image?",
                    "consent": True,
                },
            )

        self.assertEqual(response.status_code, 503)
        self.assertIn("Ollama", response.get_json()["error"])

    def test_image_question_requires_consent(self):
        response = self.client.post(
            "/api/assistant/ask",
            json={
                "image": PNG_DATA_URL,
                "question": "What is in this image?",
                "analysis_type": "object_detection",
            },
        )

        self.assertEqual(response.status_code, 403)
        self.assertIn("Consent", response.get_json()["error"])

    def test_camera_processing_setting_blocks_image_questions(self):
        self.client.put(
            "/api/settings",
            json={"camera_processing_enabled": False},
        )
        with patch("app.ask_about_image") as ask:
            response = self.client.post(
                "/api/assistant/ask",
                json={
                    "image": PNG_DATA_URL,
                    "question": "What is in this image?",
                    "consent": True,
                },
            )

        self.assertEqual(response.status_code, 403)
        self.assertIn("disabled", response.get_json()["error"])
        ask.assert_not_called()

    def test_ai_analysis_interval_is_enforced_server_side(self):
        self.client.put(
            "/api/settings",
            json={"ai_analysis_interval_seconds": 15},
        )
        app_module._last_analysis_at = time.monotonic()
        with patch("app.ask_about_image") as ask:
            response = self.client.post(
                "/api/assistant/ask",
                json={
                    "image": PNG_DATA_URL,
                    "question": "What is in this image?",
                    "consent": True,
                },
            )

        self.assertEqual(response.status_code, 429)
        self.assertGreater(int(response.headers["Retry-After"]), 0)
        ask.assert_not_called()

    def test_opted_in_analysis_history_stores_text_only_and_can_be_cleared(self):
        self.client.put("/api/settings", json={"save_analysis_history": True})
        with patch(
            "app.ask_about_image",
            return_value={"answer": "A chair is visible.", "speech_text": "A chair is visible."},
        ):
            response = self.client.post(
                "/api/assistant/ask",
                json={
                    "image": PNG_DATA_URL,
                    "question": "What is visible?",
                    "consent": True,
                },
            )
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.get_json()["history_warning"])

        history = self.client.get("/api/history").get_json()["history"]
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["question"], "What is visible?")
        self.assertEqual(history[0]["answer"], "A chair is visible.")
        self.assertNotIn("image", history[0])
        connection = sqlite3.connect(app.config["DATABASE"])
        try:
            history_columns = {
                row[1] for row in connection.execute("PRAGMA table_info(analysis_history)")
            }
        finally:
            connection.close()
        self.assertNotIn("image", history_columns)
        self.assertNotIn("image_bytes", history_columns)

        self.client.put("/api/settings", json={"save_analysis_history": False})
        self.assertEqual(len(self.client.get("/api/history").get_json()["history"]), 1)

        response = self.client.delete("/api/history")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.get("/api/history").get_json()["history"], [])

    def test_image_question_rejects_unsupported_response_language(self):
        response = self.client.post(
            "/api/assistant/ask",
            json={
                "image": PNG_DATA_URL,
                "question": "Describe this.",
                "consent": True,
                "response_language": "fr",
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("English, Telugu, or Hindi", response.get_json()["error"])

    def test_ocr_uses_selected_installed_language(self):
        with patch("app.extract_text", return_value="తెలుగు వచనం") as extract:
            response = self.client.post(
                "/api/assistant/ocr",
                json={
                    "image": PNG_DATA_URL,
                    "language": "te",
                    "consent": True,
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            {"text": "తెలుగు వచనం", "language": "te", "history_warning": None},
        )
        extract.assert_called_once_with(PNG_IMAGE, "te")

    def test_ocr_reports_missing_language_data(self):
        with patch(
            "app.extract_text",
            side_effect=TextRecognitionError("Install the 'hin' trained data."),
        ):
            response = self.client.post(
                "/api/assistant/ocr",
                json={
                    "image": PNG_DATA_URL,
                    "language": "hi",
                    "consent": True,
                },
            )

        self.assertEqual(response.status_code, 503)
        self.assertIn("hin", response.get_json()["error"])

    def test_ocr_rejects_unsupported_language(self):
        response = self.client.post(
            "/api/assistant/ocr",
            json={
                "image": PNG_DATA_URL,
                "language": "fr",
                "consent": True,
            },
        )

        self.assertEqual(response.status_code, 400)

    def test_ocr_requires_consent(self):
        response = self.client.post(
            "/api/assistant/ocr",
            json={"image": PNG_DATA_URL, "language": "en"},
        )

        self.assertEqual(response.status_code, 403)


if __name__ == "__main__":
    unittest.main()
