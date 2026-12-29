
from pathlib import Path

import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

TRAIN_FILE = BASE_DIR / "notebooks" / "final_train_matches.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load training dataset
print("Loading training dataset...")

train_data = pd.read_csv(TRAIN_FILE)

# Input features
FEATURES = [
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Season"
]

TARGET = "Match_Winner"

X_train = train_data[FEATURES].copy()
y_train = train_data[TARGET].copy()

# Convert categorical values to strings
for column in FEATURES:
    X_train[column] = X_train[column].fillna("Unknown").astype(str)

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            FEATURES
        )
    ]
)

# Random Forest model
random_forest = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

# Complete pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", random_forest)
    ]
)

# Train model
print("Training Random Forest model...")

model.fit(X_train, y_train)

# Save model
model_path = MODEL_DIR / "random_forest_model.joblib"

joblib.dump(model, model_path)

print("\nModel trained successfully!")
print("Model saved at:", model_path)
print("Training matches:", len(X_train))
print("Teams/classes:", list(model.named_steps["classifier"].classes_))
