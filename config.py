import os

class Config:
    # Secret key for Flask sessions
    SECRET_KEY = os.environ.get("SECRET_KEY") or "your_secret_key"

    # SQLite Database
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "resort_booking.db")

    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False