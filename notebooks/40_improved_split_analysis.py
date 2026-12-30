
from pathlib import Path
import pandas as pd

print("Loading complete PSL dataset...")

df = pd.read_csv(str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv"))

df = df.dropna(subset=["Match_Winner"]).copy()

df["Date"] = pd.to_datetime(df["Date"])

# Sort matches chronologically
df = df.sort_values("Date").reset_index(drop=True)

# Try 90/10 chronological split
split_index = int(len(df) * 0.90)

train_df = df.iloc[:split_index].copy()
test_df = df.iloc[split_index:].copy()

print("\n===== IMPROVED CHRONOLOGICAL SPLIT =====")

print("Total matches:", len(df))
print("Training matches:", len(train_df))
print("Testing matches:", len(test_df))

print("\nTraining period:")
print(train_df["Date"].min(), "to", train_df["Date"].max())

print("\nTesting period:")
print(test_df["Date"].min(), "to", test_df["Date"].max())

# Identify teams
training_teams = (
    set(train_df["Team1"])
    | set(train_df["Team2"])
)

testing_teams = (
    set(test_df["Team1"])
    | set(test_df["Team2"])
)

training_winners = set(train_df["Match_Winner"])

print("\n===== TEAM AVAILABILITY =====")

for team in sorted(testing_teams):

    train_appearances = (
        (train_df["Team1"] == team)
        | (train_df["Team2"] == team)
    ).sum()

    test_appearances = (
        (test_df["Team1"] == team)
        | (test_df["Team2"] == team)
    ).sum()

    train_wins = (
        train_df["Match_Winner"] == team
    ).sum()

    print(f"\n{team}")
    print("Training appearances:", train_appearances)
    print("Training wins:", train_wins)
    print("Testing appearances:", test_appearances)

    if team not in training_teams:
        print("Status: NEVER SEEN IN TRAINING")

    elif team not in training_winners:
        print("Status: Seen, but no training win")

    else:
        print("Status: Available as winner class")

# Save proposed split
train_df.to_csv(str(Path(__file__).resolve().parent / "improved_train_matches.csv"), index=False)
test_df.to_csv(str(Path(__file__).resolve().parent / "improved_test_matches.csv"), index=False)

print("\nProposed split files saved successfully!")
