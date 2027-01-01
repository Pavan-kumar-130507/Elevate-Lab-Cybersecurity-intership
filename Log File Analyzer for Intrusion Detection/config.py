import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LOG_FOLDER = os.path.join(BASE_DIR, "logs")
REPORT_FOLDER = os.path.join(BASE_DIR, "reports")
DATA_FOLDER = os.path.join(BASE_DIR, "data")

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "development-only-change-me"
)

MAX_CONTENT_LENGTH = 5 * 1024 * 1024

os.makedirs(REPORT_FOLDER, exist_ok=True)
os.makedirs(DATA_FOLDER, exist_ok=True)
