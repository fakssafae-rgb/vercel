import os
from datetime import timedelta

_HERE = os.path.abspath(os.path.dirname(__file__))

def _get_db_url():
    url = os.environ.get("DATABASE_URL", "")
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    if url:
        return url
    # Vercel has a read-only filesystem — use /tmp for SQLite
    # For production, set DATABASE_URL to a real database
    tmp_db = os.path.join("/tmp", "qatra.db")
    return f"sqlite:///{tmp_db}"


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "qatra-dev-secret-change-in-production")
    WTF_CSRF_ENABLED = True
    SQLALCHEMY_DATABASE_URI = _get_db_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    PERMANENT_SESSION_LIFETIME = __import__("datetime").timedelta(days=7)
    DEFAULT_MONTHLY_LIMIT = 3_000
    RECORDS_PER_PAGE = 20


class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(_HERE, 'instance', 'qatra.db')}"
    )

class ProductionConfig(Config):
    DEBUG = False

class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


config_map = {
    "development": DevelopmentConfig,
    "production":  ProductionConfig,
    "testing":     TestingConfig,
    "default":     ProductionConfig,
}
