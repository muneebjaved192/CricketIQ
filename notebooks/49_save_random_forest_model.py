from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "dataset" / "cleaned"
MODEL_PATH = ROOT / "models" / "random_forest_model.joblib"
METRICS_PATH = ROOT / "notebooks" / "saved_model_metrics.csv"

FEATURES = ["Team1", "Team2", "Venue", "Toss_Winner", "Toss_Decision", "Season"]
TARGET = "Match_Winner"


def swap_teams(data):
    swapped = data.copy()
    swapped["Team1"], swapped["Team2"] = data["Team2"], data["Team1"]
    return swapped


def train(data):
    both_orders = pd.concat([data, swap_teams(data)])

    model = Pipeline([
        ("preprocessor", ColumnTransformer([("categorical", OneHotEncoder(handle_unknown="ignore"), FEATURES)])),
        ("classifier", RandomForestClassifier(
            n_estimators=300, min_samples_leaf=3, random_state=42, class_weight="balanced"
        )),
    ])

    return model.fit(both_orders[FEATURES].astype(str), both_orders[TARGET])


def predict(model, data):
    classes = list(model.named_steps["classifier"].classes_)
    probabilities = (
        model.predict_proba(data[FEATURES].astype(str)) +
        model.predict_proba(swap_teams(data)[FEATURES].astype(str))
    ) / 2

    winners = []

    for scores, team1, team2 in zip(probabilities, data["Team1"], data["Team2"]):
        score1 = scores[classes.index(team1)] if team1 in classes else 0
        score2 = scores[classes.index(team2)] if team2 in classes else 0
        winners.append(team1 if score1 >= score2 else team2)

    return pd.Series(winners, index=data.index)


def evaluate(train_data, test_data):
    model = train(train_data)
    predicted = predict(model, test_data)
    actual = test_data[TARGET]
    known = actual.isin(model.named_steps["classifier"].classes_)
    precision, recall, f1, _ = precision_recall_fscore_support(actual, predicted, average="weighted", zero_division=0)

    return {
        "Training matches": len(train_data),
        "Testing matches": len(test_data),
        "Accuracy": round(accuracy_score(actual, predicted) * 100, 2),
        "Known-team matches": int(known.sum()),
        "Known-team accuracy": round(accuracy_score(actual[known], predicted[known]) * 100, 2),
        "Weighted precision": round(precision * 100, 2),
        "Weighted recall": round(recall * 100, 2),
        "Weighted F1-score": round(f1 * 100, 2),
        "Toss winner baseline": round(accuracy_score(actual, test_data["Toss_Winner"]) * 100, 2),
    }


def main():
    try:
        train_data = pd.read_csv(DATA_DIR / "train_matches.csv")
        test_data = pd.read_csv(DATA_DIR / "test_matches.csv")
        all_data = pd.read_csv(DATA_DIR / "psl_ml_dataset.csv")

        metrics = evaluate(train_data, test_data)
        pd.DataFrame(metrics.items(), columns=["Metric", "Value"]).to_csv(METRICS_PATH, index=False)
        joblib.dump(train(all_data), MODEL_PATH, compress=3)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Training failed: {error}")

    for name, value in metrics.items():
        print(f"{name}: {value}")

    print("Model trained on", len(all_data), "matches and saved to", MODEL_PATH)


if __name__ == "__main__":
    main()
