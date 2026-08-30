import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Central application configuration."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "week2-development-secret-key")
    DATABASE = os.path.join(BASE_DIR, "database", "users.db")
