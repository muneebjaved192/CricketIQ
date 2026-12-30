
from pathlib import Path
import pandas as pd

print("Loading PSL match dataset...")

df = pd.read_csv(str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv"))

# Keep matches with known winners
df = df.dropna(subset=["Match_Winner"]).copy()

df["Date"] = pd.to_datetime(df["Date"])

# Sort chronologically
df = df.sort_values(
    ["Date", "Match_ID"]
).reset_index(drop=True)

# Final cutoff date
cutoff_date = pd.Timestamp("2026-04-23")

# Date-based split
train_df = df[df["Date"] <= cutoff_date].copy()
test_df = df[df["Date"] > cutoff_date].copy()

print("\n===== FINAL CHRONOLOGICAL SPLIT =====")

print("Total matches:", len(df))
print("Training matches:", len(train_df))
print("Testing matches:", len(test_df))

print("\nTraining period:")
print(train_df["Date"].min(), "to", train_df["Date"].max())

print("\nTesting period:")
print(test_df["Date"].min(), "to", test_df["Date"].max())

# Check winner classes
training_winners = set(train_df["Match_Winner"])
testing_winners = set(test_df["Match_Winner"])

print("\n===== WINNER CLASS CHECK =====")

for team in sorted(set(df["Team1"]) | set(df["Team2"])):

    train_wins = (
        train_df["Match_Winner"] == team
    ).sum()

    test_wins = (
        test_df["Match_Winner"] == team
    ).sum()

    print(f"\n{team}")
    print("Training wins:", train_wins)
    print("Testing wins:", test_wins)

    if train_wins > 0:
        print("Status: Winner class available")
    else:
        print("Status: NOT available as winner class")

# Check missing winner classes
missing_classes = testing_winners - training_winners

print("\n===== FINAL VALIDATION =====")

if len(missing_classes) == 0:
    print("SUCCESS: All testing winner classes exist in training.")
else:
    print("WARNING: Some testing winner classes are missing:")
    print(missing_classes)

# Save new datasets
train_df.to_csv(
    str(Path(__file__).resolve().parent / "final_train_matches.csv"),
    index=False
)

test_df.to_csv(
    str(Path(__file__).resolve().parent / "final_test_matches.csv"),
    index=False
)

print("\nFinal training and testing files saved!")
