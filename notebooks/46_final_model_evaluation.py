
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)

print("Loading prediction results...")

df = pd.read_csv(str(Path(__file__).resolve().parent / "match_specific_predictions.csv"))

# Actual and predicted winners
y_true = df["Actual_Winner"]
y_pred = df["Predicted_Winner"]

# All teams appearing in actual or predicted results
labels = sorted(set(y_true) | set(y_pred))

# Calculate evaluation metrics
accuracy = accuracy_score(y_true, y_pred)

precision = precision_score(
    y_true, y_pred,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_true, y_pred,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_true, y_pred,
    average="weighted",
    zero_division=0
)

print("\n===== FINAL MODEL EVALUATION =====")

print("Total Matches:", len(df))
print("Correct Predictions:", (y_true == y_pred).sum())
print("Incorrect Predictions:", (y_true != y_pred).sum())

print(f"\nAccuracy: {accuracy * 100:.2f}%")
print(f"Weighted Precision: {precision:.4f}")
print(f"Weighted Recall: {recall:.4f}")
print(f"Weighted F1-Score: {f1:.4f}")

# Classification report
report = classification_report(
    y_true,
    y_pred,
    labels=labels,
    zero_division=0,
    output_dict=True
)

report_df = pd.DataFrame(report).transpose()

print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(
    y_true,
    y_pred,
    labels=labels,
    zero_division=0
))

report_df.to_csv(str(Path(__file__).resolve().parent / "final_classification_report.csv"))

# Confusion matrix
cm = confusion_matrix(
    y_true,
    y_pred,
    labels=labels
)

cm_df = pd.DataFrame(
    cm,
    index=labels,
    columns=labels
)

cm_df.to_csv(str(Path(__file__).resolve().parent / "final_confusion_matrix.csv"))

plt.figure(figsize=(11, 8))

sns.heatmap(
    cm_df,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.title("Random Forest - Final Confusion Matrix")
plt.xlabel("Predicted Winner")
plt.ylabel("Actual Winner")
plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()

plt.savefig(
    str(Path(__file__).resolve().parent / "final_confusion_matrix.png"),
    dpi=300
)

plt.show()

# Save overall metrics
metrics = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Weighted Precision",
        "Weighted Recall",
        "Weighted F1-Score",
        "Total Matches"
    ],
    "Value": [
        accuracy,
        precision,
        recall,
        f1,
        len(df)
    ]
})

metrics.to_csv(str(Path(__file__).resolve().parent / "final_model_metrics.csv"), index=False)

print("\n===== FILES SAVED SUCCESSFULLY =====")
print("1. final_classification_report.csv")
print("2. final_confusion_matrix.csv")
print("3. final_confusion_matrix.png")
print("4. final_model_metrics.csv")

print("\nFinal evaluation completed!")
