
from pathlib import Path
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.inspection import permutation_importance
from sklearn.metrics import accuracy_score

print("Loading training and testing data...")

# Load datasets
train_df = pd.read_csv(str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "train_matches.csv"))
test_df = pd.read_csv(str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "test_matches.csv"))

# Features and target
categorical_features = [
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Season"
]

X_train = train_df[categorical_features].astype(str)
y_train = train_df["Match_Winner"]

X_test = test_df[categorical_features].astype(str)
y_test = test_df["Match_Winner"]

print("Training Random Forest V1...")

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

# Random Forest model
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

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n===== MODEL PERFORMANCE =====")
print("Testing Matches:", len(X_test))
print("Accuracy:", round(accuracy * 100, 2), "%")

# Evaluate feature importance on known teams
known_mask = y_test.isin(model.classes_)

X_known = X_test.loc[known_mask]
y_known = y_test.loc[known_mask]

print("\nKnown-team testing matches:", len(X_known))

# Permutation importance
print("\nCalculating Feature Importance...")

importance = permutation_importance(
    model,
    X_known,
    y_known,
    n_repeats=20,
    random_state=42,
    scoring="accuracy"
)

# Create importance table
importance_df = pd.DataFrame({
    "Feature": categorical_features,
    "Importance": importance.importances_mean,
    "Standard_Deviation": importance.importances_std
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\n===== FEATURE IMPORTANCE RESULTS =====")

for index, row in importance_df.iterrows():
    print(
        f"{row['Feature']}: "
        f"{row['Importance']:.4f} "
        f"(+/- {row['Standard_Deviation']:.4f})"
    )

# Save results
importance_df.to_csv(
    "feature_importance_results.csv",
    index=False
)

print("\nFeature importance results saved successfully!")

