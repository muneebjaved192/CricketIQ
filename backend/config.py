import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

DATA_DIR = BASE_DIR / "dataset" / "cleaned"
MODEL_PATH = BASE_DIR / "models" / "random_forest_model.joblib"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "*").split(",")
    if origin.strip()
]
