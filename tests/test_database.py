from datetime import datetime, timezone
import os
import sqlite3
import tempfile
import unittest

from sqlalchemy import inspect

from database import (
    AnalysisHistory,
    AppSettings,
    ActivityLogs,
    User,
    check_database_connection,
    clear_analysis_history,
    clear_legacy_database_data,
    create_analysis_record,
    create_user,
    delete_all_user_data,
    dispose_database,
    get_activity_logs,
    get_analysis_history,
    get_engine,
    get_settings,
    get_user,
    get_user_profile,
    initialize_database,
    log_activity,
    save_user_profile,
    update_analysis_status,
    update_settings,
)


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.database_path = os.path.join(self.temp_directory.name, "drishti.db")
        self.addCleanup(self.cleanup_database)
        initialize_database(self.database_path)

    def cleanup_database(self):
        dispose_database(self.database_path)
        self.temp_directory.cleanup()

    def test_initialization_creates_expected_tables_and_checks_live_connection(self):
        self.assertTrue(os.path.isfile(self.database_path))
        tables = set(inspect(get_engine(self.database_path)).get_table_names())
        self.assertEqual(
            tables,
            {"Users", "AnalysisHistory", "AppSettings", "ActivityLogs"},
        )
        self.assertEqual(
            check_database_connection(self.database_path)["status"],
            "connected",
        )
        self.assertEqual(get_settings(self.database_path)["interface_language"], "en")

    def test_user_analysis_settings_and_activity_crud(self):
        user = create_user(self.database_path, "test-reader")
        self.assertEqual(get_user(self.database_path, user["user_id"])["username"], "test-reader")
        with self.assertRaises(ValueError):
            create_user(self.database_path, "  ")

        record = create_analysis_record(
            self.database_path,
            "vision",
            "Describe the room.",
            "",
            status="processing",
            user_id=user["user_id"],
        )
        updated_record = update_analysis_status(
            self.database_path,
            record["id"],
            "completed",
            "A chair is visible.",
        )
        self.assertEqual(updated_record["processing_status"], "completed")
        self.assertEqual(updated_record["result_summary"], "A chair is visible.")
        history = get_analysis_history(self.database_path)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["question"], "Describe the room.")

        saved = update_settings(
            self.database_path,
            {
                "interface_language": "te",
                "speech_language": "hi",
                "speech_rate": 1.4,
                "speech_voice_uri": "voice-uri",
                "object_detection_confidence": 0.65,
            },
        )
        self.assertEqual(saved["interface_language"], "te")
        self.assertEqual(saved["speech_language"], "hi")
        self.assertEqual(get_settings(self.database_path)["speech_rate"], 1.4)
        with self.assertRaises(ValueError):
            update_settings(self.database_path, {"speech_rate": 3.0})

        log_activity(
            self.database_path,
            "vision",
            "Image question analysis completed",
            user_id=user["user_id"],
        )
        activities = get_activity_logs(self.database_path)
        self.assertEqual(len(activities), 1)
        self.assertEqual(activities[0]["status"], "completed")

        clear_analysis_history(self.database_path)
        self.assertEqual(get_analysis_history(self.database_path), [])
        self.assertIsNone(update_analysis_status(self.database_path, record["id"], "failed"))

    def test_profile_is_saved_and_linked_to_future_analysis_records(self):
        self.assertIsNone(get_user_profile(self.database_path))
        profile = save_user_profile(self.database_path, "local-reader")
        self.assertEqual(profile["username"], "local-reader")
        self.assertEqual(get_user_profile(self.database_path), profile)

        record = create_analysis_record(
            self.database_path,
            "object_detection",
            "Identify visible objects.",
            "A chair appears on image-left.",
        )
        self.assertEqual(record["user_id"], profile["user_id"])

        updated = save_user_profile(self.database_path, "reader-profile")
        self.assertEqual(updated["user_id"], profile["user_id"])
        self.assertEqual(updated["username"], "reader-profile")

        self.assertIsNone(save_user_profile(self.database_path, ""))
        self.assertIsNone(get_user_profile(self.database_path))
        history = get_analysis_history(self.database_path)
        self.assertEqual(len(history), 1)
        self.assertIsNone(history[0]["user_id"])
        self.assertEqual(history[0]["result_summary"], "A chair appears on image-left.")

    def test_schema_migration_preserves_existing_history_and_settings(self):
        old_path = os.path.join(self.temp_directory.name, "before-migration.db")
        old_timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        connection = sqlite3.connect(old_path)
        try:
            connection.execute(
                'CREATE TABLE "Users" ('
                "user_id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "username VARCHAR(80) NOT NULL UNIQUE, "
                "created_at DATETIME NOT NULL)"
            )
            connection.execute(
                'CREATE TABLE "AnalysisHistory" ('
                "id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, "
                "analysis_type VARCHAR(32) NOT NULL "
                "CHECK (analysis_type IN ('vision', 'ocr')), "
                "question VARCHAR(500) NOT NULL, result_summary TEXT NOT NULL, "
                "timestamp DATETIME NOT NULL, processing_status VARCHAR(20) NOT NULL, "
                "FOREIGN KEY(user_id) REFERENCES Users(user_id) ON DELETE SET NULL)"
            )
            connection.execute(
                "CREATE INDEX ix_AnalysisHistory_timestamp "
                'ON "AnalysisHistory" (timestamp)'
            )
            connection.execute(
                'INSERT INTO "Users" (user_id, username, created_at) '
                "VALUES (1, 'reader', ?)",
                (old_timestamp,),
            )
            connection.execute(
                'CREATE TABLE "AppSettings" ('
                "id INTEGER PRIMARY KEY CHECK (id = 1), "
                "language VARCHAR(8) NOT NULL, speech_language VARCHAR(8) NOT NULL, "
                "ocr_language VARCHAR(8) NOT NULL, font_size INTEGER NOT NULL, "
                "high_contrast BOOLEAN NOT NULL, spoken_confirmations BOOLEAN NOT NULL, "
                "speech_voice_uri VARCHAR(256) NOT NULL, speech_rate DOUBLE NOT NULL, "
                "automatic_speech_output BOOLEAN NOT NULL, "
                "object_detection_confidence DOUBLE NOT NULL, "
                "ai_analysis_interval_seconds INTEGER NOT NULL, "
                "capture_max_dimension INTEGER NOT NULL, "
                "camera_processing_enabled BOOLEAN NOT NULL, "
                "save_analysis_history BOOLEAN NOT NULL)"
            )
            connection.execute(
                'INSERT INTO "AppSettings" VALUES '
                "(1, 'te', 'hi', 'en', 20, 0, 1, '', 1.0, 1, 0.5, 0, 1280, 1, 1)"
            )
            connection.execute(
                'INSERT INTO "AnalysisHistory" '
                "(id, user_id, analysis_type, question, result_summary, timestamp, "
                "processing_status) VALUES (7, 1, 'vision', 'Describe the room.', "
                "'A table is visible.', ?, 'completed')",
                (old_timestamp,),
            )
            connection.commit()
        finally:
            connection.close()

        initialize_database(old_path)
        self.addCleanup(dispose_database, old_path)
        self.assertEqual(get_settings(old_path)["interface_language"], "te")
        history = get_analysis_history(old_path)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["id"], 7)
        self.assertEqual(history[0]["user_id"], 1)
        self.assertEqual(history[0]["result_summary"], "A table is visible.")
        indexes = {
            index["name"]
            for index in inspect(get_engine(old_path)).get_indexes("AnalysisHistory")
        }
        self.assertIn("ix_AnalysisHistory_timestamp", indexes)

        new_record = create_analysis_record(
            old_path,
            "scene_description",
            "Describe the visible scene.",
            "A table is visible.",
        )
        self.assertEqual(new_record["analysis_type"], "scene_description")
        self.assertEqual(len(get_analysis_history(old_path)), 2)

    def test_delete_saved_data_clears_text_records_and_resets_settings(self):
        user = create_user(self.database_path, "delete-me")
        create_analysis_record(
            self.database_path,
            "ocr",
            "Read visible text",
            "EXIT",
            user_id=user["user_id"],
        )
        log_activity(self.database_path, "ocr", "Text recognition completed")
        update_settings(
            self.database_path,
            {"speech_language": "te", "save_analysis_history": True},
        )

        settings = delete_all_user_data(self.database_path)

        self.assertEqual(settings["speech_language"], "en")
        self.assertFalse(settings["save_analysis_history"])
        self.assertEqual(get_analysis_history(self.database_path), [])
        self.assertEqual(get_activity_logs(self.database_path), [])
        self.assertIsNone(get_user(self.database_path, user["user_id"]))

    def test_previous_sqlite_settings_and_history_are_migrated(self):
        legacy_path = os.path.join(self.temp_directory.name, "legacy.sqlite3")
        connection = sqlite3.connect(legacy_path)
        try:
            connection.execute(
                "CREATE TABLE user_settings ("
                "id INTEGER PRIMARY KEY, interface_language TEXT NOT NULL, "
                "speech_language TEXT NOT NULL, save_analysis_history INTEGER NOT NULL)"
            )
            connection.execute(
                "INSERT INTO user_settings VALUES (1, 'te', 'hi', 1)"
            )
            connection.execute(
                "CREATE TABLE analysis_history ("
                "id INTEGER PRIMARY KEY, created_at TEXT NOT NULL, kind TEXT NOT NULL, "
                "question TEXT NOT NULL, answer TEXT NOT NULL)"
            )
            connection.execute(
                "INSERT INTO analysis_history VALUES (?, ?, ?, ?, ?)",
                (
                    7,
                    datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "ocr",
                    "Read visible text",
                    "EXIT",
                ),
            )
            connection.commit()
        finally:
            connection.close()

        migrated_path = os.path.join(self.temp_directory.name, "migrated.db")
        initialize_database(migrated_path, legacy_database_path=legacy_path)
        self.addCleanup(dispose_database, migrated_path)

        self.assertEqual(get_settings(migrated_path)["interface_language"], "te")
        self.assertEqual(get_settings(migrated_path)["speech_language"], "hi")
        history = get_analysis_history(migrated_path)
        self.assertEqual(history[0]["id"], 7)
        self.assertEqual(history[0]["result_summary"], "EXIT")
        self.assertEqual(history[0]["processing_status"], "completed")

        clear_legacy_database_data(legacy_path, reset_preferences=True)
        connection = sqlite3.connect(legacy_path)
        try:
            self.assertEqual(
                connection.execute("SELECT COUNT(*) FROM analysis_history").fetchone()[0],
                0,
            )
            self.assertEqual(
                connection.execute(
                    "SELECT interface_language FROM user_settings WHERE id = 1"
                ).fetchone()[0],
                "en",
            )
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
