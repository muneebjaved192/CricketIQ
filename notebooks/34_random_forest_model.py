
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
# STEP 1: LOAD TRAINING AND TEST DATA
# =====================================

train_path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "train_matches.csv")

test_path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "test_matches.csv")

train_df = pd.read_csv(train_path)

test_df = pd.read_csv(test_path)


# =====================================
# STEP 2: SELECT FEATURES AND TARGET
# =====================================

features = [
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Season"
]

target = "Match_Winner"

X_train = train_df[features].copy()

y_train = train_df[target].copy()

X_test = test_df[features].copy()

y_test = test_df[target].copy()


# =====================================
# STEP 3: CONVERT FEATURES TO STRINGS
# =====================================

X_train = X_train.astype(str)

X_test = X_test.astype(str)


# =====================================
# STEP 4: ENCODE CATEGORICAL DATA
# =====================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            features
        )
    ]
)


# =====================================
# STEP 5: CREATE RANDOM FOREST MODEL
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

print("Training Random Forest Model...")

model.fit(X_train, y_train)


# =====================================
# STEP 7: MAKE PREDICTIONS
# =====================================

predictions = model.predict(X_test)


# Separate known and unseen teams
known_classes = model.named_steps["classifier"].classes_

known_mask = y_test.isin(known_classes)

print("\n===== KNOWN TEAM EVALUATION =====")

print("Known-team matches:", known_mask.sum())

print("Unseen-team matches:", (~known_mask).sum())

if known_mask.sum() > 0:
    known_accuracy = accuracy_score(
        y_test[known_mask],
        predictions[known_mask]
    )

    print(
        "Accuracy on known teams:",
        round(known_accuracy * 100, 2),
        "%"
    )

print("\nUnseen teams in testing data:")
print(y_test[~known_mask].value_counts())


# =====================================
# STEP 8: EVALUATE MODEL
# =====================================

accuracy = accuracy_score(y_test, predictions)

print("\n===== RANDOM FOREST MODEL RESULTS =====")

print("\nTotal Training Matches:", len(X_train))

print("Total Testing Matches:", len(X_test))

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

print("\n===== CONFUSION MATRIX =====")

classes = model.named_steps["classifier"].classes_

cm = confusion_matrix(
    y_test,
    predictions,
    labels=classes
)

cm_df = pd.DataFrame(
    cm,
    index=classes,
    columns=classes
)

print(cm_df)


# =====================================
# STEP 11: MODEL CLASSES
# =====================================

print("\n===== TEAMS LEARNED BY MODEL =====")

print(classes)


# =====================================
# STEP 12: COMPLETION
# =====================================

print("\nRandom Forest Model Training Completed!")
