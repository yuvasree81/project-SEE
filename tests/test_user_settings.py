import os
import sqlite3
import tempfile
import unittest

from backend.user_settings import (
    DEFAULT_SETTINGS,
    get_settings,
    initialize_database,
    update_settings,
)
from database import dispose_database


class UserSettingsTests(unittest.TestCase):
    def test_capture_resolution_is_saved_and_validated(self):
        with tempfile.TemporaryDirectory() as directory:
            database = os.path.join(directory, "settings.sqlite3")
            initialize_database(database)

            self.assertEqual(get_settings(database)["capture_max_dimension"], 1280)
            saved = update_settings(database, {"capture_max_dimension": 720})
            self.assertEqual(saved["capture_max_dimension"], 720)
            with self.assertRaisesRegex(ValueError, "capture_max_dimension"):
                update_settings(database, {"capture_max_dimension": 500})
            dispose_database(database)

    def test_existing_database_is_migrated_with_quality_preserving_default(self):
        with tempfile.TemporaryDirectory() as directory:
            database = os.path.join(directory, "legacy.sqlite3")
            old_settings = {
                key: value
                for key, value in DEFAULT_SETTINGS.items()
                if key != "capture_max_dimension"
            }
            columns = ", ".join(f"{key} NOT NULL" for key in old_settings)
            names = ", ".join(old_settings)
            placeholders = ", ".join("?" for _ in old_settings)
            connection = sqlite3.connect(database)
            connection.execute(
                f"CREATE TABLE user_settings (id INTEGER PRIMARY KEY, {columns})"
            )
            connection.execute(
                f"INSERT INTO user_settings (id, {names}) VALUES (1, {placeholders})",
                tuple(old_settings.values()),
            )
            connection.commit()
            connection.close()

            initialize_database(database)

            self.assertEqual(get_settings(database)["capture_max_dimension"], 1280)
            dispose_database(database)


if __name__ == "__main__":
    unittest.main()
