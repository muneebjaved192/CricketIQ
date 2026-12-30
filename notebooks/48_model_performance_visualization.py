
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading model evaluation results...")

# Load evaluation files
metrics = pd.read_csv(str(Path(__file__).resolve().parent / "final_model_metrics.csv"))
report = pd.read_csv(str(Path(__file__).resolve().parent / "final_classification_report.csv"), index_col=0)

sns.set_theme(style="whitegrid")

# --------------------------------
# CHART 1: Overall Model Metrics
# --------------------------------

main_metrics = metrics[
    metrics["Metric"].isin([
        "Accuracy",
        "Weighted Precision",
        "Weighted Recall",
        "Weighted F1-Score"
    ])
].copy()

plt.figure(figsize=(9, 5))

sns.barplot(
    data=main_metrics,
    x="Metric",
    y="Value"
)

plt.title("Random Forest - Overall Performance")
plt.ylabel("Score")
plt.xlabel("Evaluation Metrics")
plt.ylim(0, 1)
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(str(Path(__file__).resolve().parent / "model_overall_performance.png"), dpi=300)
plt.show()

# --------------------------------
# CHART 2: Team-wise F1 Scores
# --------------------------------

team_report = report[
    ~report.index.isin([
        "accuracy",
        "macro avg",
        "weighted avg"
    ])
].copy()

team_report = team_report[
    team_report.index.isin([
        "Hyderabad Kingsmen",
        "Islamabad United",
        "Karachi Kings",
        "Lahore Qalandars",
        "Peshawar Zalmi",
        "Rawalpindiz"
    ])
]

plt.figure(figsize=(10, 5))

sns.barplot(
    x=team_report.index,
    y=team_report["f1-score"]
)

plt.title("Team-wise F1 Score")
plt.xlabel("Teams")
plt.ylabel("F1 Score")
plt.ylim(0, 1)
plt.xticks(rotation=35, ha="right")
plt.tight_layout()

plt.savefig("team_wise_f1_score.png", dpi=300)
plt.show()

# --------------------------------
# CHART 3: Precision vs Recall
# --------------------------------

plt.figure(figsize=(10, 5))

team_report[["precision", "recall"]].plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Team-wise Precision vs Recall")
plt.xlabel("Teams")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=35, ha="right")
plt.legend(title="Metrics")
plt.tight_layout()

plt.savefig(str(Path(__file__).resolve().parent / "precision_recall_comparison.png"), dpi=300)
plt.show()

print("\n===== VISUALIZATION COMPLETED =====")
print("1. model_overall_performance.png")
print("2. team_wise_f1_score.png")
print("3. precision_recall_comparison.png")
