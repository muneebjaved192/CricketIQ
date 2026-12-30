
from pathlib import Path
import pandas as pd
import numpy as np

# Load match-specific predictions
df = pd.read_csv(str(Path(__file__).resolve().parent / "match_specific_predictions.csv"))

# Normalize the two teams' probabilities
total = df["Team1_Probability"] + df["Team2_Probability"]

df["Team1_Normalized"] = np.where(
    total > 0,
    df["Team1_Probability"] / total * 100,
    0
)

df["Team2_Normalized"] = np.where(
    total > 0,
    df["Team2_Probability"] / total * 100,
    0
)

# Display normalized predictions
print("\n===== NORMALIZED MATCH PREDICTIONS =====")

for index, row in df.iterrows():

    print(f"\nMatch: {index + 1}")

    print(
        f"{row['Team1']}: "
        f"{row['Team1_Normalized']:.2f}%"
    )

    print(
        f"{row['Team2']}: "
        f"{row['Team2_Normalized']:.2f}%"
    )

    print(f"Predicted Winner: {row['Predicted_Winner']}")
    print(f"Actual Winner: {row['Actual_Winner']}")
    print(f"Correct: {row['Correct']}")

# Save results
df.to_csv(str(Path(__file__).resolve().parent / "prediction_score_analysis.csv"), index=False)

print("\n===== ANALYSIS COMPLETED =====")
print("Results saved: prediction_score_analysis.csv")
