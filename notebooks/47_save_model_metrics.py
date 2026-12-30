
from pathlib import Path
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Load predictions
df = pd.read_csv(str(Path(__file__).resolve().parent / "match_specific_predictions.csv"))

y_true = df["Actual_Winner"]
y_pred = df["Predicted_Winner"]

# Calculate metrics
metrics = {
    "Metric": [
        "Accuracy",
        "Weighted Precision",
        "Weighted Recall",
        "Weighted F1-Score",
        "Total Matches",
        "Correct Predictions",
        "Incorrect Predictions"
    ],
    "Value": [
        accuracy_score(y_true, y_pred),
        precision_score(y_true, y_pred, average="weighted", zero_division=0),
        recall_score(y_true, y_pred, average="weighted", zero_division=0),
        f1_score(y_true, y_pred, average="weighted", zero_division=0),
        len(df),
        (y_true == y_pred).sum(),
        (y_true != y_pred).sum()
    ]
}

metrics_df = pd.DataFrame(metrics)

metrics_df.to_csv(str(Path(__file__).resolve().parent / "final_model_metrics.csv"), index=False)

print("\n===== MODEL METRICS SAVED =====")
print(metrics_df.to_string(index=False))
print("\nFile: final_model_metrics.csv")
