
from pathlib import Path
import pandas as pd

print("Loading PSL match dataset...")

df = pd.read_csv(str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv"))

df = df.dropna(subset=["Match_Winner"]).copy()

df["Date"] = pd.to_datetime(df["Date"])

new_teams = [
    "Hyderabad Kingsmen",
    "Rawalpindiz"
]

print("\n===== NEW TEAMS MATCH HISTORY =====")

for team in new_teams:

    team_df = df[
        (df["Team1"] == team) |
        (df["Team2"] == team)
    ].copy()

    team_df = team_df.sort_values("Date")

    print("\n" + "=" * 55)
    print("TEAM:", team)
    print("Total matches:", len(team_df))

    print("\nMatch-by-match history:")

    for _, row in team_df.iterrows():

        opponent = (
            row["Team2"]
            if row["Team1"] == team
            else row["Team1"]
        )

        result = (
            "WON"
            if row["Match_Winner"] == team
            else "LOST"
        )

        print(
            f"Date: {row['Date'].date()} | "
            f"Opponent: {opponent} | "
            f"Result: {result}"
        )

    wins = (team_df["Match_Winner"] == team).sum()

    print("\nTotal Wins:", wins)
    print("Total Losses:", len(team_df) - wins)

print("\nMatch history analysis completed!")
