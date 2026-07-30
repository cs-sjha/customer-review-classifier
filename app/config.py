import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Paths (overridable via env)
DATA_PATH = Path(os.getenv("DATA_PATH", BASE_DIR / "data" / "reviews.csv"))
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", BASE_DIR / "output"))
CLASSIFIED_OUTPUT = Path(os.getenv("CLASSIFIED_OUTPUT", OUTPUT_DIR / "classified_reviews.csv"))
SUMMARY_OUTPUT = Path(os.getenv("SUMMARY_OUTPUT", OUTPUT_DIR / "summary.json"))

# Model / runtime settings
SENTIMENT_THRESHOLD = float(os.getenv("SENTIMENT_THRESHOLD", "0.65"))

# API / server
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))
