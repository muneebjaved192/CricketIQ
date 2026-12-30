
from pathlib import Path
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

print("Loading final training and testing datasets...")

# Load our new split
train_df = pd.read_csv(str(Path(__file__).resolve().parent / "final_train_matches.csv"))
test_df = pd.read_csv(str(Path(__file__).resolve().parent / "final_test_matches.csv"))

# Selected pre-match features
categorical_features = [
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Season"
]

# Prepare training data
X_train = train_df[categorical_features].astype(str)
y_train = train_df["Match_Winner"].astype(str)

# Prepare testing data
X_test = test_df[categorical_features].astype(str)
y_test = test_df["Match_Winner"].astype(str)

print("\n===== DATASET INFORMATION =====")
print("Training matches:", len(X_train))
print("Testing matches:", len(X_test))

print("\nTraining winner classes:")
print(sorted(y_train.unique()))

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ]
)

# Random Forest
rf_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

# Complete pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", rf_model)
    ]
)

print("\nTraining Improved Random Forest Model...")

# Train model
model.fit(X_train, y_train)

# Predict winners
predictions = model.predict(X_test)

# Prediction probabilities
probabilities = model.predict_proba(X_test)

confidence = probabilities.max(axis=1) * 100

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("\n===== IMPROVED RANDOM FOREST RESULTS =====")

print("Training Matches:", len(X_train))
print("Testing Matches:", len(X_test))
print("Number of Winner Classes:", len(model.classes_))

print("\nAccuracy:", round(accuracy * 100, 2), "%")

print("\n===== CLASSIFICATION REPORT =====")

print(
    classification_report(
        y_test,
        predictions,
        labels=model.classes_,
        zero_division=0
    )
)

print("\n===== CONFUSION MATRIX =====")

cm = confusion_matrix(
    y_test,
    predictions,
    labels=model.classes_
)

print("Class order:")
print(list(model.classes_))
print(cm)

# Display individual predictions
print("\n===== MATCH WINNER PREDICTIONS =====")

for i in range(len(X_test)):

    print("\nMatch:", i + 1)
    print("Team 1:", X_test.iloc[i]["Team1"])
    print("Team 2:", X_test.iloc[i]["Team2"])
    print("Actual Winner:", y_test.iloc[i])
    print("Predicted Winner:", predictions[i])
    print("Prediction Confidence:", round(confidence[i], 2), "%")

# Save predictions
results_df = test_df[
    ["Date", "Team1", "Team2", "Match_Winner"]
].copy()

results_df["Predicted_Winner"] = predictions
results_df["Prediction_Confidence"] = confidence.round(2)

results_df["Correct_Prediction"] = (
    results_df["Match_Winner"]
    == results_df["Predicted_Winner"]
)

results_df.to_csv(
    str(Path(__file__).resolve().parent / "improved_rf_predictions.csv"),
    index=False
)

print("\nPredictions saved successfully!")
print("File: improved_rf_predictions.csv")

print("\nImproved Random Forest training completed!")
