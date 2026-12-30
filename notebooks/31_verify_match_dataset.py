
from pathlib import Path
import pandas as pd

path = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv")

df = pd.read_csv(path)

print("===== DATASET VERIFICATION =====")

print("\nTotal Matches:", len(df))

print("\nSeasons:")
print(sorted(df["Season"].dropna().unique()))

print("\nUnique Teams:")
teams = sorted(set(df["Team1"].dropna()) | set(df["Team2"].dropna()))
print(teams)

print("\nTotal Teams:", len(teams))

print("\nMatches Per Team:")

team_matches = pd.concat([
    df["Team1"],
    df["Team2"]
]).value_counts()

print(team_matches)

print("\nWins Per Team:")
print(df["Match_Winner"].value_counts())

print("\nDuplicate Match IDs:")
print(df["Match_ID"].duplicated().sum())

print("\nDuplicate Match Records:")
print(df.duplicated(subset=["Date", "Team1", "Team2"]).sum())

print("\n===== VERIFICATION COMPLETED =====")

