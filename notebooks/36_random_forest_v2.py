
from pathlib import Path
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# =====================================
# STEP 1: LOAD HISTORICAL DATASET
# =====================================

path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_historical_features.csv")

df = pd.read_csv(path)

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values("Date").reset_index(drop=True)


# =====================================
# STEP 2: SELECT FEATURES
# =====================================

categorical_features = [
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Season"
]

numeric_features = [
    "Team1_Previous_Matches",
    "Team1_Previous_Wins",
    "Team1_Win_Rate",
    "Team2_Previous_Matches",
    "Team2_Previous_Wins",
    "Team2_Win_Rate"
]

features = categorical_features + numeric_features

target = "Match_Winner"

X = df[features].copy()
y = df[target].copy()


# =====================================
# STEP 3: CHRONOLOGICAL SPLIT
# =====================================

split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index].copy()
X_test = X.iloc[split_index:].copy()

y_train = y.iloc[:split_index].copy()
y_test = y.iloc[split_index:].copy()

X_train[categorical_features] = (
    X_train[categorical_features].astype(str)
)

X_test[categorical_features] = (
    X_test[categorical_features].astype(str)
)


# =====================================
# STEP 4: PREPROCESSING
# =====================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


# =====================================
# STEP 5: RANDOM FOREST MODEL
# =====================================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                class_weight="balanced"
            )
        )
    ]
)


# =====================================
# STEP 6: TRAIN MODEL
# =====================================

print("Training Improved Random Forest Model...")

model.fit(X_train, y_train)


# =====================================
# STEP 7: PREDICTIONS
# =====================================

predictions = model.predict(X_test)


# =====================================
# STEP 8: EVALUATION
# =====================================

accuracy = accuracy_score(y_test, predictions)

print("\n===== RANDOM FOREST V2 RESULTS =====")

print("Training Matches:", len(X_train))
print("Testing Matches:", len(X_test))

print("\nAccuracy:", round(accuracy * 100, 2), "%")


# =====================================
# STEP 9: CLASSIFICATION REPORT
# =====================================

print("\n===== CLASSIFICATION REPORT =====")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


# =====================================
# STEP 10: CONFUSION MATRIX
# =====================================

classes = model.named_steps["classifier"].classes_

cm = confusion_matrix(
    y_test,
    predictions,
    labels=classes
)

print("\n===== CONFUSION MATRIX =====")

print(
    pd.DataFrame(
        cm,
        index=classes,
        columns=classes
    )
)


# =====================================
# STEP 11: KNOWN TEAM EVALUATION
# =====================================

known_mask = y_test.isin(classes)

print("\n===== KNOWN TEAM EVALUATION =====")

print("Known-team matches:", known_mask.sum())

print("Unseen-team matches:", (~known_mask).sum())

if known_mask.sum() > 0:

    known_accuracy = accuracy_score(
        y_test[known_mask],
        predictions[known_mask]
    )

    print(
        "Known-team Accuracy:",
        round(known_accuracy * 100, 2),
        "%"
    )


# =====================================
# STEP 12: COMPLETION
# =====================================

print("\nRandom Forest V2 Training Completed!")
