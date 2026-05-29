import os
from dotenv import load_dotenv

# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()


class Config:

    # ==========================================
    # SECRET KEY
    # ==========================================

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "mashayu_secret_key"
    )

    # ==========================================
    # DATABASE CONFIG
    # ==========================================

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///database/db.sqlite3"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ==========================================
    # OPENAI API
    # ==========================================

    OPENAI_API_KEY = os.getenv(
        "OPENAI_API_KEY"
    )

    # ==========================================
    # UPLOAD CONFIG
    # ==========================================

    UPLOAD_FOLDER = os.path.join(
        "static",
        "uploads"
    )

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "pdf",
        "docx",
        "pptx",
        "txt"
    }

    # ==========================================
    # SESSION CONFIG
    # ==========================================

    SESSION_COOKIE_HTTPONLY = True

    SESSION_COOKIE_SECURE = False

    PERMANENT_SESSION_LIFETIME = 3600

    # ==========================================
    # DEBUG MODE
    # ==========================================

    DEBUG = True

    # ==========================================
    # APP INFORMATION
    # ==========================================

    APP_NAME = "MASHAYU AI"

    APP_VERSION = "1.0.0"

    APP_DESCRIPTION = (
        "Smart Learning Companion "
        "powered by Artificial Intelligence"
    )

    # ==========================================
    # QUIZ SETTINGS
    # ==========================================

    QUIZ_QUESTION_LIMIT = 10

    QUIZ_PASSING_SCORE = 70

    # ==========================================
    # AI SETTINGS
    # ==========================================

    AI_MODEL = "gpt-3.5-turbo"

    AI_MAX_TOKENS = 500

    AI_TEMPERATURE = 0.7

    # ==========================================
    # STATIC FOLDER
    # ==========================================

    STATIC_FOLDER = "static"

    TEMPLATE_FOLDER = "templates"

    # ==========================================
    # DATABASE BACKUP
    # ==========================================

    BACKUP_FOLDER = "backup"

    # ==========================================
    # LOGGING
    # ==========================================

    LOG_LEVEL = "DEBUG"

    # ==========================================
    # SECURITY
    # ==========================================

    PASSWORD_MIN_LENGTH = 8

    ENABLE_EMAIL_VERIFICATION = False

    # ==========================================
    # CACHE SETTINGS
    # ==========================================

    CACHE_TYPE = "simple"

    CACHE_DEFAULT_TIMEOUT = 300

    # ==========================================
    # PAGINATION
    # ==========================================

    POSTS_PER_PAGE = 10

    USERS_PER_PAGE = 10

    # ==========================================
    # FILE VALIDATION
    # ==========================================

    @staticmethod
    def allowed_file(filename):

        return (
            "." in filename and
            filename.rsplit(".", 1)[1].lower()
            in Config.ALLOWED_EXTENSIONS
        )

    # ==========================================
    # DISPLAY CONFIG
    # ==========================================

    @staticmethod
    def show_config():

        print("========== MASHAYU AI CONFIG ==========")

        print(f"APP NAME: {Config.APP_NAME}")

        print(f"VERSION: {Config.APP_VERSION}")

        print(f"DATABASE: {Config.SQLALCHEMY_DATABASE_URI}")

        print(f"UPLOAD FOLDER: {Config.UPLOAD_FOLDER}")

        print("======================================")