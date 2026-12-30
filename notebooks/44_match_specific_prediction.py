
from pathlib import Path
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

print("Loading training and testing datasets...")

# Load datasets
train_df = pd.read_csv(str(Path(__file__).resolve().parent / "final_train_matches.csv"))
test_df = pd.read_csv(str(Path(__file__).resolve().parent / "final_test_matches.csv"))

# Features
categorical_features = [
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Season"
]

# Training data
X_train = train_df[categorical_features].astype(str)
y_train = train_df["Match_Winner"].astype(str)

# Testing data
X_test = test_df[categorical_features].astype(str)
y_test = test_df["Match_Winner"].astype(str)

print("\nTraining Random Forest...")

# Preprocessor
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

# Pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", rf_model)
    ]
)

# Train
model.fit(X_train, y_train)

print("Model trained successfully!")

# Get prediction probabilities
probabilities = model.predict_proba(X_test)

classes = model.named_steps["classifier"].classes_

results = []

print("\n===== MATCH-SPECIFIC PREDICTIONS =====")

for i in range(len(X_test)):

    team1 = X_test.iloc[i]["Team1"]
    team2 = X_test.iloc[i]["Team2"]

    actual_winner = y_test.iloc[i]

    # Get probabilities of both playing teams
    team1_probability = probabilities[i][
        list(classes).index(team1)
    ]

    team2_probability = probabilities[i][
        list(classes).index(team2)
    ]

    # Compare only the two playing teams
    if team1_probability >= team2_probability:
        predicted_winner = team1
        confidence = team1_probability * 100
    else:
        predicted_winner = team2
        confidence = team2_probability * 100

    correct = predicted_winner == actual_winner

    print("\nMatch:", i + 1)
    print("Team 1:", team1)
    print("Team 1 Probability:", round(team1_probability * 100, 2), "%")

    print("Team 2:", team2)
    print("Team 2 Probability:", round(team2_probability * 100, 2), "%")

    print("Actual Winner:", actual_winner)
    print("Predicted Winner:", predicted_winner)
    print("Confidence:", round(confidence, 2), "%")
    print("Correct:", correct)

    results.append({
        "Date": test_df.iloc[i]["Date"],
        "Team1": team1,
        "Team2": team2,
        "Actual_Winner": actual_winner,
        "Predicted_Winner": predicted_winner,
        "Team1_Probability": round(team1_probability * 100, 2),
        "Team2_Probability": round(team2_probability * 100, 2),
        "Confidence": round(confidence, 2),
        "Correct": correct
    })

# Create results DataFrame
results_df = pd.DataFrame(results)

# Calculate accuracy
accuracy = results_df["Correct"].mean() * 100

print("\n===== FINAL MATCH-SPECIFIC RESULTS =====")

print("Total Matches:", len(results_df))
print("Correct Predictions:", results_df["Correct"].sum())
print("Incorrect Predictions:", (~results_df["Correct"]).sum())

print("Accuracy:", round(accuracy, 2), "%")

# Save results
results_df.to_csv(
    str(Path(__file__).resolve().parent / "match_specific_predictions.csv"),
    index=False
)

print("\nResults saved successfully!")
print("File: match_specific_predictions.csv")
