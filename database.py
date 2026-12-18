from datetime import datetime, timezone
import os
from pathlib import Path
import sqlite3
import threading

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    create_engine,
    event,
    func,
    select,
    text,
)
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from sqlalchemy.engine import URL


PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_DATABASE_PATH = PROJECT_ROOT / "drishti.db"
DEFAULT_SETTINGS = {
    "interface_language": "en",
    "speech_language": "en",
    "ocr_language": "en",
    "font_size": 18,
    "high_contrast": False,
    "spoken_confirmations": True,
    "speech_voice_uri": "",
    "speech_rate": 1.0,
    "automatic_speech_output": True,
    "object_detection_confidence": 0.5,
    "ai_analysis_interval_seconds": 0,
    "capture_max_dimension": 1280,
    "camera_processing_enabled": True,
    "save_analysis_history": False,
}
SUPPORTED_LANGUAGES = {"en", "te", "hi"}
ANALYSIS_INTERVALS = {0, 5, 15, 30, 60}
CAPTURE_MAX_DIMENSIONS = {480, 720, 960, 1280}
FONT_SIZES = {18, 20, 24, 28}
MAX_HISTORY_ENTRIES = 100
MAX_ACTIVITY_ENTRIES = 500
_BOOLEAN_SETTINGS = {
    "high_contrast",
    "spoken_confirmations",
    "automatic_speech_output",
    "camera_processing_enabled",
    "save_analysis_history",
}
_INTEGER_SETTINGS = {"font_size", "ai_analysis_interval_seconds", "capture_max_dimension"}
_REAL_SETTINGS = {"speech_rate", "object_detection_confidence"}
_LANGUAGE_SETTINGS = {"interface_language", "speech_language", "ocr_language"}
_SUPPORTED_ANALYSIS_TYPES = {"vision", "ocr", "object_detection", "scene_description"}
_SUPPORTED_ACTIVITY_STATUSES = {"completed", "failed"}
_ENGINE_LOCK = threading.Lock()
_ENGINES = {}
_SESSION_FACTORIES = {}


class DatabaseConnectionError(Exception):
    """Raised when the local SQLite database cannot be accessed."""


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "Users"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )


class AnalysisHistory(Base):
    __tablename__ = "AnalysisHistory"
    __table_args__ = (
        CheckConstraint(
            "analysis_type IN ('vision', 'ocr', 'object_detection', 'scene_description')",
            name="ck_analysis_history_type",
        ),
        CheckConstraint(
            "processing_status IN ('processing', 'completed', 'failed')",
            name="ck_analysis_history_status",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("Users.user_id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    analysis_type: Mapped[str] = mapped_column(String(32), nullable=False)
    question: Mapped[str] = mapped_column(String(500), nullable=False, default="")
    result_summary: Mapped[str] = mapped_column(Text, nullable=False, default="")
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        index=True,
    )
    processing_status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="completed",
    )


class AppSettings(Base):
    __tablename__ = "AppSettings"
    __table_args__ = (CheckConstraint("id = 1", name="ck_app_settings_singleton"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, default=1)
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("Users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    language: Mapped[str] = mapped_column(String(8), nullable=False, default="en")
    speech_language: Mapped[str] = mapped_column(String(8), nullable=False, default="en")
    ocr_language: Mapped[str] = mapped_column(String(8), nullable=False, default="en")
    font_size: Mapped[int] = mapped_column(Integer, nullable=False, default=18)
    high_contrast: Mapped[bool] = mapped_column(nullable=False, default=False)
    spoken_confirmations: Mapped[bool] = mapped_column(nullable=False, default=True)
    speech_voice_uri: Mapped[str] = mapped_column(String(256), nullable=False, default="")
    speech_rate: Mapped[float] = mapped_column(nullable=False, default=1.0)
    automatic_speech_output: Mapped[bool] = mapped_column(nullable=False, default=True)
    object_detection_confidence: Mapped[float] = mapped_column(nullable=False, default=0.5)
    ai_analysis_interval_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    capture_max_dimension: Mapped[int] = mapped_column(Integer, nullable=False, default=1280)
    camera_processing_enabled: Mapped[bool] = mapped_column(nullable=False, default=True)
    save_analysis_history: Mapped[bool] = mapped_column(nullable=False, default=False)


class ActivityLogs(Base):
    __tablename__ = "ActivityLogs"
    __table_args__ = (
        CheckConstraint(
            "status IN ('completed', 'failed')",
            name="ck_activity_logs_status",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("Users.user_id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    feature_name: Mapped[str] = mapped_column(String(50), nullable=False)
    activity_description: Mapped[str] = mapped_column(String(300), nullable=False)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        index=True,
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False)


def _database_path(database_path=None):
    configured = database_path or os.environ.get(
        "PROJECT_SEE_DATABASE",
        str(DEFAULT_DATABASE_PATH),
    )
    return Path(configured).expanduser().resolve()


def get_engine(database_path=None):
    path = _database_path(database_path)
    key = str(path)
    with _ENGINE_LOCK:
        engine = _ENGINES.get(key)
        if engine is None:
            path.parent.mkdir(parents=True, exist_ok=True)
            engine = create_engine(
                URL.create("sqlite+pysqlite", database=key),
                connect_args={"timeout": 5},
                pool_pre_ping=True,
            )

            @event.listens_for(engine, "connect")
            def _set_sqlite_pragmas(connection, _record):
                cursor = connection.cursor()
                cursor.execute("PRAGMA foreign_keys = ON")
                cursor.execute("PRAGMA secure_delete = ON")
                cursor.execute("PRAGMA busy_timeout = 5000")
                cursor.close()

            _ENGINES[key] = engine
            _SESSION_FACTORIES[key] = sessionmaker(
                bind=engine,
                expire_on_commit=False,
            )
        return engine


def _session_factory(database_path=None):
    engine = get_engine(database_path)
    return _SESSION_FACTORIES[str(_database_path(database_path))]


def _settings_values(settings):
    values = {key: settings[key] for key in DEFAULT_SETTINGS}
    values["language"] = values.pop("interface_language")
    return values


def _settings_dict(model):
    return {
        "interface_language": model.language,
        "speech_language": model.speech_language,
        "ocr_language": model.ocr_language,
        "font_size": model.font_size,
        "high_contrast": bool(model.high_contrast),
        "spoken_confirmations": bool(model.spoken_confirmations),
        "speech_voice_uri": model.speech_voice_uri,
        "speech_rate": model.speech_rate,
        "automatic_speech_output": bool(model.automatic_speech_output),
        "object_detection_confidence": model.object_detection_confidence,
        "ai_analysis_interval_seconds": model.ai_analysis_interval_seconds,
        "capture_max_dimension": model.capture_max_dimension,
        "camera_processing_enabled": bool(model.camera_processing_enabled),
        "save_analysis_history": bool(model.save_analysis_history),
    }


def _validate_settings(settings):
    if not isinstance(settings, dict):
        raise ValueError("Settings must be sent as a JSON object.")

    unknown = set(settings) - set(DEFAULT_SETTINGS)
    if unknown:
        raise ValueError(f"Unknown setting: {sorted(unknown)[0]}.")

    validated = {}
    for key, value in settings.items():
        if key in _BOOLEAN_SETTINGS:
            if type(value) is not bool:
                raise ValueError(f"{key} must be true or false.")
            validated[key] = value
        elif key in _LANGUAGE_SETTINGS:
            if not isinstance(value, str) or value not in SUPPORTED_LANGUAGES:
                raise ValueError(f"{key} must be en, te, or hi.")
            validated[key] = value
        elif key == "speech_voice_uri":
            if not isinstance(value, str) or len(value) > 256:
                raise ValueError("speech_voice_uri must be a string up to 256 characters.")
            validated[key] = value.strip()
        elif key in _INTEGER_SETTINGS:
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{key} must be an integer.")
            allowed = {
                "font_size": FONT_SIZES,
                "ai_analysis_interval_seconds": ANALYSIS_INTERVALS,
                "capture_max_dimension": CAPTURE_MAX_DIMENSIONS,
            }[key]
            if value not in allowed:
                raise ValueError(f"{key} must be one of {sorted(allowed)}.")
            validated[key] = value
        elif key in _REAL_SETTINGS:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{key} must be a number.")
            numeric_value = float(value)
            if key == "speech_rate":
                if not 0.5 <= numeric_value <= 2.0:
                    raise ValueError("speech_rate must be between 0.5 and 2.0.")
                if abs(numeric_value * 10 - round(numeric_value * 10)) > 1e-8:
                    raise ValueError("speech_rate must use 0.1 increments.")
            else:
                if not 0.1 <= numeric_value <= 0.9:
                    raise ValueError(
                        "object_detection_confidence must be between 0.1 and 0.9."
                    )
                if abs(numeric_value * 20 - round(numeric_value * 20)) > 1e-8:
                    raise ValueError(
                        "object_detection_confidence must use 0.05 increments."
                    )
            validated[key] = numeric_value
    return validated


def _read_legacy_data(legacy_database_path):
    if not legacy_database_path:
        return {}, []
    path = Path(legacy_database_path).expanduser().resolve()
    if not path.is_file():
        return {}, []
    try:
        connection = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True, timeout=5)
        connection.row_factory = sqlite3.Row
        try:
            tables = {
                row["name"]
                for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
            }
            settings = {}
            history = []
            if "user_settings" in tables:
                row = connection.execute(
                    "SELECT * FROM user_settings WHERE id = 1"
                ).fetchone()
                if row is not None:
                    settings = dict(row)
            if "analysis_history" in tables:
                history = [
                    dict(row)
                    for row in connection.execute(
                        "SELECT id, created_at, kind, question, answer "
                        "FROM analysis_history ORDER BY id ASC LIMIT ?",
                        (MAX_HISTORY_ENTRIES,),
                    )
                ]
            return settings, history
        finally:
            connection.close()
    except (OSError, sqlite3.Error) as error:
        raise DatabaseConnectionError(
            "The previous local database could not be migrated."
        ) from error


def _legacy_settings(settings):
    migrated = dict(DEFAULT_SETTINGS)
    for key in migrated:
        if key in settings:
            migrated[key] = settings[key]
    for key in _BOOLEAN_SETTINGS:
        if key in settings:
            migrated[key] = bool(settings[key])
    return _validate_settings(migrated)


def _migrate_analysis_history_types(engine):
    with engine.begin() as connection:
        table_sql = connection.execute(
            text(
                "SELECT sql FROM sqlite_master "
                "WHERE type = 'table' AND name = 'AnalysisHistory'"
            )
        ).scalar_one_or_none()
        if not table_sql:
            return
        if "'object_detection'" in table_sql and "'scene_description'" in table_sql:
            return

        columns = {
            row[1]
            for row in connection.exec_driver_sql(
                'PRAGMA table_info("AnalysisHistory")'
            )
        }
        expected_columns = {
            "id",
            "user_id",
            "analysis_type",
            "question",
            "result_summary",
            "timestamp",
            "processing_status",
        }
        if columns != expected_columns:
            raise DatabaseConnectionError(
                "The local analysis history schema is not supported for migration."
            )

        schema_objects = connection.execute(
            text(
                "SELECT sql FROM sqlite_master "
                "WHERE tbl_name = 'AnalysisHistory' "
                "AND type IN ('index', 'trigger') AND sql IS NOT NULL"
            )
        ).scalars().all()
        connection.exec_driver_sql(
            'CREATE TABLE "AnalysisHistory_new" ('
            "id INTEGER NOT NULL, "
            "user_id INTEGER, "
            "analysis_type VARCHAR(32) NOT NULL, "
            "question VARCHAR(500) NOT NULL, "
            "result_summary TEXT NOT NULL, "
            "timestamp DATETIME NOT NULL, "
            "processing_status VARCHAR(20) NOT NULL, "
            "PRIMARY KEY (id), "
            "CONSTRAINT ck_analysis_history_type CHECK "
            "(analysis_type IN ('vision', 'ocr', 'object_detection', 'scene_description')), "
            "CONSTRAINT ck_analysis_history_status CHECK "
            "(processing_status IN ('processing', 'completed', 'failed')), "
            'FOREIGN KEY(user_id) REFERENCES "Users" (user_id) ON DELETE SET NULL'
            ")"
        )
        connection.exec_driver_sql(
            'INSERT INTO "AnalysisHistory_new" '
            '(id, user_id, analysis_type, question, result_summary, timestamp, processing_status) '
            'SELECT id, user_id, analysis_type, question, result_summary, timestamp, '
            'processing_status FROM "AnalysisHistory"'
        )
        connection.exec_driver_sql('DROP TABLE "AnalysisHistory"')
        connection.exec_driver_sql(
            'ALTER TABLE "AnalysisHistory_new" RENAME TO "AnalysisHistory"'
        )
        for schema_sql in schema_objects:
            connection.exec_driver_sql(schema_sql)


def _migrate_settings_user_reference(engine):
    with engine.begin() as connection:
        columns = {
            row[1]
            for row in connection.exec_driver_sql('PRAGMA table_info("AppSettings")')
        }
        if "user_id" not in columns:
            connection.exec_driver_sql(
                'ALTER TABLE "AppSettings" ADD COLUMN user_id INTEGER '
                'REFERENCES "Users" (user_id) ON DELETE SET NULL'
            )


def clear_legacy_database_data(legacy_database_path, reset_preferences=False):
    if not legacy_database_path:
        return
    path = Path(legacy_database_path).expanduser().resolve()
    if not path.is_file():
        return
    try:
        connection = sqlite3.connect(str(path), timeout=5)
        try:
            connection.execute("PRAGMA secure_delete = ON")
            connection.execute("BEGIN")
            tables = {
                row[0]
                for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
            }
            if "analysis_history" in tables:
                connection.execute("DELETE FROM analysis_history")
            if reset_preferences and "user_settings" in tables:
                columns = {
                    row[1]
                    for row in connection.execute("PRAGMA table_info(user_settings)")
                }
                updates = {
                    key: value
                    for key, value in DEFAULT_SETTINGS.items()
                    if key in columns
                }
                assignments = ", ".join(f"{key} = ?" for key in updates)
                values = [
                    int(value) if key in _BOOLEAN_SETTINGS else value
                    for key, value in updates.items()
                ]
                if updates:
                    connection.execute(
                        f"UPDATE user_settings SET {assignments} WHERE id = 1",
                        values,
                    )
            connection.commit()
            connection.execute("VACUUM")
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()
    except (OSError, sqlite3.Error) as error:
        raise DatabaseConnectionError(
            "The previous local database data could not be deleted."
        ) from error


def initialize_database(database_path=None, legacy_database_path=None):
    try:
        engine = get_engine(database_path)
        Base.metadata.create_all(engine)
        _migrate_analysis_history_types(engine)
        _migrate_settings_user_reference(engine)
        factory = _session_factory(database_path)
        with factory.begin() as session:
            current_settings = session.get(AppSettings, 1)
            if current_settings is None:
                old_settings, old_history = _read_legacy_data(legacy_database_path)
                if old_settings:
                    session.add(
                        AppSettings(
                            id=1,
                            **_settings_values(_legacy_settings(old_settings)),
                        )
                    )
                else:
                    session.add(
                        AppSettings(id=1, **_settings_values(DEFAULT_SETTINGS))
                    )

                if old_history and session.scalar(
                    select(func.count()).select_from(AnalysisHistory)
                ) == 0:
                    for entry in old_history:
                        created_at = datetime.fromisoformat(entry["created_at"])
                        if created_at.tzinfo is None:
                            created_at = created_at.replace(tzinfo=timezone.utc)
                        session.add(
                            AnalysisHistory(
                                id=entry["id"],
                                analysis_type=entry["kind"],
                                question=entry["question"],
                                result_summary=entry["answer"],
                                timestamp=created_at,
                                processing_status="completed",
                            )
                        )
    except (OSError, SQLAlchemyError, ValueError) as error:
        raise DatabaseConnectionError(
            "The local SQLite database could not be initialized."
        ) from error


def check_database_connection(database_path=None):
    try:
        with get_engine(database_path).connect() as connection:
            result = connection.execute(text("SELECT 1")).scalar_one()
        if result != 1:
            raise SQLAlchemyError("Database connectivity check returned an unexpected value.")
        return {"status": "connected", "message": "SQLite connection is ready."}
    except (OSError, SQLAlchemyError) as error:
        return {
            "status": "unavailable",
            "message": "The local SQLite database is unavailable.",
        }


def create_user(database_path, username):
    if not isinstance(username, str):
        raise ValueError("Username must be text.")
    username = username.strip()
    if not username or len(username) > 80:
        raise ValueError("Username must contain 1 to 80 characters.")
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            user = User(username=username)
            session.add(user)
            session.flush()
            return {
                "user_id": user.user_id,
                "username": user.username,
                "created_at": _datetime_iso(user.created_at),
            }
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The user record could not be saved."
        ) from error


def get_user(database_path, user_id):
    if isinstance(user_id, bool) or not isinstance(user_id, int) or user_id < 1:
        raise ValueError("User ID must be a positive integer.")
    try:
        factory = _session_factory(database_path)
        with factory() as session:
            user = session.get(User, user_id)
            if user is None:
                return None
            return {
                "user_id": user.user_id,
                "username": user.username,
                "created_at": _datetime_iso(user.created_at),
            }
    except SQLAlchemyError as error:
        raise DatabaseConnectionError("The user record could not be read.") from error


def get_user_profile(database_path):
    try:
        factory = _session_factory(database_path)
        with factory() as session:
            settings = session.get(AppSettings, 1)
            if settings is None or settings.user_id is None:
                return None
            user = session.get(User, settings.user_id)
            if user is None:
                return None
            return {
                "user_id": user.user_id,
                "username": user.username,
                "created_at": _datetime_iso(user.created_at),
            }
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The local profile could not be read."
        ) from error


def save_user_profile(database_path, username):
    if not isinstance(username, str):
        raise ValueError("Profile name must be text.")
    username = username.strip()
    if len(username) > 80:
        raise ValueError("Profile name must be 80 characters or fewer.")

    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            settings = session.get(AppSettings, 1)
            if settings is None:
                settings = AppSettings(id=1, **_settings_values(DEFAULT_SETTINGS))
                session.add(settings)
                session.flush()

            if not username:
                user = session.get(User, settings.user_id) if settings.user_id else None
                settings.user_id = None
                if user is not None:
                    session.delete(user)
                return None

            user = session.get(User, settings.user_id) if settings.user_id else None
            if user is None:
                user = User(username=username)
                session.add(user)
            else:
                user.username = username
            session.flush()
            settings.user_id = user.user_id
            profile = {
                "user_id": user.user_id,
                "username": user.username,
                "created_at": _datetime_iso(user.created_at),
            }
            return profile
    except IntegrityError as error:
        raise ValueError("That profile name is already in use on this device.") from error
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The local profile could not be saved."
        ) from error


def get_settings(database_path):
    try:
        factory = _session_factory(database_path)
        with factory() as session:
            settings = session.get(AppSettings, 1)
            if settings is None:
                raise DatabaseConnectionError("The application settings record is missing.")
            return _settings_dict(settings)
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The local settings database could not be read."
        ) from error


def update_settings(database_path, updates):
    validated = _validate_settings(updates)
    if not validated:
        return get_settings(database_path)
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            settings = session.get(AppSettings, 1)
            if settings is None:
                settings = AppSettings(id=1, **_settings_values(DEFAULT_SETTINGS))
                session.add(settings)
            for key, value in validated.items():
                setattr(
                    settings,
                    "language" if key == "interface_language" else key,
                    value,
                )
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The local settings database could not be updated."
        ) from error
    return get_settings(database_path)


def reset_settings(database_path):
    return update_settings(database_path, DEFAULT_SETTINGS)


def delete_all_user_data(database_path):
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            session.query(AnalysisHistory).delete(synchronize_session=False)
            session.query(ActivityLogs).delete(synchronize_session=False)
            session.query(User).delete(synchronize_session=False)
            settings = session.get(AppSettings, 1)
            if settings is None:
                settings = AppSettings(id=1, **_settings_values(DEFAULT_SETTINGS))
                session.add(settings)
            else:
                for key, value in _settings_values(DEFAULT_SETTINGS).items():
                    setattr(settings, key, value)
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "Saved local data could not be deleted."
        ) from error
    return get_settings(database_path)


def create_analysis_record(
    database_path,
    analysis_type,
    question,
    result_summary,
    status="completed",
    user_id=None,
):
    if not isinstance(analysis_type, str) or analysis_type not in _SUPPORTED_ANALYSIS_TYPES:
        raise ValueError(
            "Analysis type must be vision, ocr, object_detection, or scene_description."
        )
    if not isinstance(question, str) or len(question) > 500:
        raise ValueError("Analysis question must be text up to 500 characters.")
    if not isinstance(result_summary, str) or len(result_summary) > 4000:
        raise ValueError("Analysis summary must be text up to 4000 characters.")
    if status not in {"processing", "completed", "failed"}:
        raise ValueError("Analysis status must be processing, completed, or failed.")
    if user_id is not None and (
        isinstance(user_id, bool) or not isinstance(user_id, int) or user_id < 1
    ):
        raise ValueError("User ID must be a positive integer.")
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            if user_id is None:
                settings = session.get(AppSettings, 1)
                user_id = settings.user_id if settings is not None else None
            record = AnalysisHistory(
                user_id=user_id,
                analysis_type=analysis_type,
                question=question,
                result_summary=result_summary,
                processing_status=status,
            )
            session.add(record)
            session.flush()
            excess = session.scalar(
                select(func.count()).select_from(AnalysisHistory)
            ) - MAX_HISTORY_ENTRIES
            if excess > 0:
                oldest_ids = session.scalars(
                    select(AnalysisHistory.id)
                    .order_by(
                        AnalysisHistory.timestamp.asc(),
                        AnalysisHistory.id.asc(),
                    )
                    .limit(excess)
                ).all()
                session.query(AnalysisHistory).filter(
                    AnalysisHistory.id.in_(oldest_ids)
                ).delete(synchronize_session=False)
            return _history_dict(record)
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The analysis record could not be saved."
        ) from error


def update_analysis_status(database_path, analysis_id, status, result_summary=None):
    if isinstance(analysis_id, bool) or not isinstance(analysis_id, int) or analysis_id < 1:
        raise ValueError("Analysis ID must be a positive integer.")
    if status not in {"processing", "completed", "failed"}:
        raise ValueError("Analysis status must be processing, completed, or failed.")
    if result_summary is not None and (
        not isinstance(result_summary, str) or len(result_summary) > 4000
    ):
        raise ValueError("Analysis summary must be text up to 4000 characters.")
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            record = session.get(AnalysisHistory, analysis_id)
            if record is None:
                return None
            record.processing_status = status
            if result_summary is not None:
                record.result_summary = result_summary
            session.flush()
            return _history_dict(record)
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The analysis record could not be updated."
        ) from error


def _datetime_iso(value):
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.isoformat(timespec="seconds")


def _history_dict(record):
    timestamp = _datetime_iso(record.timestamp)
    return {
        "id": record.id,
        "user_id": record.user_id,
        "analysis_type": record.analysis_type,
        "result_summary": record.result_summary,
        "timestamp": timestamp,
        "processing_status": record.processing_status,
        "kind": record.analysis_type,
        "question": record.question,
        "answer": record.result_summary,
        "created_at": timestamp,
    }


def save_analysis_history(database_path, kind, question, answer):
    create_analysis_record(
        database_path,
        analysis_type=kind,
        question=question,
        result_summary=answer,
        status="completed",
    )


def get_analysis_history(database_path, limit=100):
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 500:
        raise ValueError("History limit must be from 1 to 500.")
    try:
        factory = _session_factory(database_path)
        with factory() as session:
            records = session.scalars(
                select(AnalysisHistory)
                .order_by(AnalysisHistory.timestamp.desc(), AnalysisHistory.id.desc())
                .limit(limit)
            ).all()
            return [_history_dict(record) for record in records]
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The local analysis history could not be read."
        ) from error


def clear_analysis_history(database_path):
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            session.query(AnalysisHistory).delete(synchronize_session=False)
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The local analysis history could not be cleared."
        ) from error


def log_activity(
    database_path,
    feature_name,
    activity_description,
    status="completed",
    user_id=None,
):
    if not isinstance(feature_name, str) or not feature_name.strip() or len(feature_name) > 50:
        raise ValueError("Feature name must contain 1 to 50 characters.")
    if (
        not isinstance(activity_description, str)
        or not activity_description.strip()
        or len(activity_description) > 300
    ):
        raise ValueError("Activity description must contain 1 to 300 characters.")
    if status not in _SUPPORTED_ACTIVITY_STATUSES:
        raise ValueError("Activity status must be completed or failed.")
    try:
        factory = _session_factory(database_path)
        with factory.begin() as session:
            session.add(
                ActivityLogs(
                    user_id=user_id,
                    feature_name=feature_name.strip(),
                    activity_description=activity_description.strip(),
                    status=status,
                )
            )
            excess = session.scalar(
                select(func.count()).select_from(ActivityLogs)
            ) - MAX_ACTIVITY_ENTRIES
            if excess > 0:
                oldest_ids = session.scalars(
                    select(ActivityLogs.id)
                    .order_by(ActivityLogs.timestamp.asc(), ActivityLogs.id.asc())
                    .limit(excess)
                ).all()
                session.query(ActivityLogs).filter(
                    ActivityLogs.id.in_(oldest_ids)
                ).delete(synchronize_session=False)
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The activity log could not be saved."
        ) from error


def get_activity_logs(database_path, limit=100):
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 500:
        raise ValueError("Activity limit must be from 1 to 500.")
    try:
        factory = _session_factory(database_path)
        with factory() as session:
            logs = session.scalars(
                select(ActivityLogs)
                .order_by(ActivityLogs.timestamp.desc(), ActivityLogs.id.desc())
                .limit(limit)
            ).all()
            return [
                {
                    "id": entry.id,
                    "user_id": entry.user_id,
                    "feature_name": entry.feature_name,
                    "activity_description": entry.activity_description,
                    "timestamp": _datetime_iso(entry.timestamp),
                    "status": entry.status,
                }
                for entry in logs
            ]
    except SQLAlchemyError as error:
        raise DatabaseConnectionError(
            "The activity log could not be read."
        ) from error


def dispose_database(database_path=None):
    path = _database_path(database_path)
    key = str(path)
    with _ENGINE_LOCK:
        engine = _ENGINES.pop(key, None)
        _SESSION_FACTORIES.pop(key, None)
    if engine is not None:
        engine.dispose()
