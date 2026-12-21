# MYSQL_HOST = 'localhost'
# MYSQL_USER = 'root'
# MYSQL_PASSWORD = ''
# MYSQL_DB = 'smart_ai_interview'
# SECRET_KEY = 'smart_ai_secret_key'
# UPLOAD_FOLDER = 'static/uploads/'
import os


class Config:
    """Base configuration"""

    # Security
    SECRET_KEY = os.environ.get("SECRET_KEY") or "super_secret_dev_key"

    # MySQL Configuration
    MYSQL_HOST = os.environ.get("MYSQL_HOST") or "localhost"
    MYSQL_USER = os.environ.get("MYSQL_USER") or "root"
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD") or ""
    MYSQL_DB = os.environ.get("MYSQL_DB") or "smart_ai_interview"
    MYSQL_CURSORCLASS = 'DictCursor'


    # Upload Configuration
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER") or "static/uploads"
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB max file size

    # Allowed Extensions
    ALLOWED_EXTENSIONS = {"pdf", "docx"}

    # Debug mode (override in production)
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


class DevelopmentConfig(Config):
    DEBUG = True
