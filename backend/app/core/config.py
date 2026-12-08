import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent
APP_DIR = BASE_DIR / "app"
DATA_DIR = Path(os.getenv("DATA_DIR", str(BASE_DIR / "data")))
ML_ARTIFACTS_DIR = Path(os.getenv("ML_ARTIFACTS_DIR", str(APP_DIR / "ml" / "artifacts")))
UPLOADS_DIR = DATA_DIR / "uploads"

DATA_DIR.mkdir(parents=True, exist_ok=True)
ML_ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

# Database
TESTING = os.getenv("TESTING", "0") == "1"
DB_NAME = os.getenv("DB_NAME", "rescuenet_test.db" if TESTING else "rescuenet.db")
DB_PATH = DATA_DIR / DB_NAME
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Project Metadata
PROJECT_NAME = "RESCUENET AI"
VERSION = "1.0.0"
DESCRIPTION = "AI-Driven Disaster Intelligence, Emergency Decision Support, and Resource Optimization Platform"

# Chennai Geographic Center for Context
DEFAULT_MAP_CENTER = {"lat": 13.0827, "lng": 80.2707, "zoom": 11}
