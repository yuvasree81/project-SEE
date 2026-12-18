from database import (
    ANALYSIS_INTERVALS,
    CAPTURE_MAX_DIMENSIONS,
    DEFAULT_SETTINGS,
    FONT_SIZES,
    MAX_HISTORY_ENTRIES,
    SUPPORTED_LANGUAGES,
    DatabaseConnectionError,
    clear_analysis_history,
    delete_all_user_data,
    get_analysis_history,
    get_settings,
    initialize_database,
    save_analysis_history,
    update_settings,
)


SettingsDatabaseError = DatabaseConnectionError


def reset_settings(database_path):
    from database import reset_settings as reset

    return reset(database_path)
