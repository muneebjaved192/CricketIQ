
from pathlib import Path
import pandas as pd

# =====================================
# STEP 1: LOAD DATASET
# =====================================

input_path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_ml_dataset.csv")

output_path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_historical_features.csv")

df = pd.read_csv(input_path)

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values("Date").reset_index(drop=True)


# =====================================
# STEP 2: CREATE TEAM HISTORY
# =====================================

team_history = {}

# New historical feature columns
df["Team1_Previous_Matches"] = 0
df["Team1_Previous_Wins"] = 0
df["Team1_Win_Rate"] = 0.0

df["Team2_Previous_Matches"] = 0
df["Team2_Previous_Wins"] = 0
df["Team2_Win_Rate"] = 0.0


# =====================================
# STEP 3: CALCULATE PAST PERFORMANCE
# =====================================

# Process matches date by date.
# Same-day results are not used for other matches
# on that same date.

for date, group in df.groupby("Date", sort=True):

    # First calculate features using past matches only
    for idx in group.index:

        team1 = df.at[idx, "Team1"]
        team2 = df.at[idx, "Team2"]

        history1 = team_history.get(
            team1, {"matches": 0, "wins": 0}
        )

        history2 = team_history.get(
            team2, {"matches": 0, "wins": 0}
        )

        df.at[idx, "Team1_Previous_Matches"] = history1["matches"]
        df.at[idx, "Team1_Previous_Wins"] = history1["wins"]

        df.at[idx, "Team1_Win_Rate"] = (
            history1["wins"] / history1["matches"]
            if history1["matches"] > 0 else 0
        )

        df.at[idx, "Team2_Previous_Matches"] = history2["matches"]
        df.at[idx, "Team2_Previous_Wins"] = history2["wins"]

        df.at[idx, "Team2_Win_Rate"] = (
            history2["wins"] / history2["matches"]
            if history2["matches"] > 0 else 0
        )

    # After all matches on this date have features,
    # update team history using their results.

    for idx in group.index:

        team1 = df.at[idx, "Team1"]
        team2 = df.at[idx, "Team2"]
        winner = df.at[idx, "Match_Winner"]

        for team in [team1, team2]:

            if team not in team_history:
                team_history[team] = {
                    "matches": 0,
                    "wins": 0
                }

            team_history[team]["matches"] += 1

        if winner == team1 or winner == team2:
            team_history[winner]["wins"] += 1


# =====================================
# STEP 4: SAVE HISTORICAL DATASET
# =====================================

df.to_csv(output_path, index=False)


# =====================================
# STEP 5: DISPLAY RESULTS
# =====================================

print("===== HISTORICAL FEATURES CREATED =====")

print("\nTotal Matches:", len(df))

print("\nNew Historical Features:")

new_features = [
    "Team1_Previous_Matches",
    "Team1_Previous_Wins",
    "Team1_Win_Rate",
    "Team2_Previous_Matches",
    "Team2_Previous_Wins",
    "Team2_Win_Rate"
]

print(df[new_features].head(10).to_string(index=False))

print("\nMissing Values:")
print(df[new_features].isnull().sum())

print("\nNew Dataset Columns:")
print(df.columns.tolist())

print("\nDataset saved successfully:")
print(output_path)
