
from pathlib import Path
import pandas as pd

path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_ml_dataset.csv")

df = pd.read_csv(path)

# Sort matches by date
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# 80% training and 20% testing
split_index = int(len(df) * 0.80)

train_df = df.iloc[:split_index].copy()
test_df = df.iloc[split_index:].copy()

print("===== CHRONOLOGICAL TRAIN TEST SPLIT =====")

print("\nTotal Matches:", len(df))

print("\nTraining Matches:", len(train_df))
print("Training Start:", train_df["Date"].min())
print("Training End:", train_df["Date"].max())

print("\nTesting Matches:", len(test_df))
print("Testing Start:", test_df["Date"].min())
print("Testing End:", test_df["Date"].max())

print("\nTraining Winner Distribution:")
print(train_df["Match_Winner"].value_counts())

print("\nTesting Winner Distribution:")
print(test_df["Match_Winner"].value_counts())

# Save separate datasets
train_df.to_csv(
    str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "train_matches.csv"),
    index=False
)

test_df.to_csv(
    str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "test_matches.csv"),
    index=False
)

print("\nTraining and testing CSV files saved successfully!")
