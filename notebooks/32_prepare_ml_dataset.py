
from pathlib import Path
import pandas as pd

input_path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv")

output_path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_ml_dataset.csv")

df = pd.read_csv(input_path)

# Remove matches without a winner
df = df.dropna(subset=["Match_Winner"]).copy()

# Keep only pre-match features and prediction target
features = [
    "Date",
    "Season",
    "Team1",
    "Team2",
    "Venue",
    "Toss_Winner",
    "Toss_Decision",
    "Match_Winner"
]

ml_df = df[features].copy()

# Remove rows with missing required information
ml_df = ml_df.dropna(subset=features)

# Sort chronologically
ml_df["Date"] = pd.to_datetime(ml_df["Date"])
ml_df = ml_df.sort_values("Date")

# Save dataset
ml_df.to_csv(output_path, index=False)

print("===== ML DATASET PREPARED =====")

print("Total usable matches:", len(ml_df))

print("\nFeatures:")
print(ml_df.columns.tolist())

print("\nMissing values:")
print(ml_df.isnull().sum())

print("\nWinner distribution:")
print(ml_df["Match_Winner"].value_counts())

print("\nSaved at:")
print(output_path)
