from pathlib import Path

class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent
    DB_PATH = BASE_DIR / "images.db"
    FRONTEND_DIR = BASE_DIR.parent / "frontend"
    CLEANUP_INTERVAL_SEC = 300
    FILE_MAX_AGE_SEC = 600
