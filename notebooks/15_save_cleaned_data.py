
import pandas as pd
from pathlib import Path

# Project paths
root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

# Create cleaned folder if it does not exist
output.mkdir(parents=True, exist_ok=True)

# 1. Clean batting records
batting_file = data / "Batting records" / "Highest individual score.csv"
batting = pd.read_csv(batting_file)

batting["Not_Out"] = batting["Runs"].astype(str).str.endswith("*")

batting["Runs_Clean"] = pd.to_numeric(
    batting["Runs"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

batting.to_csv(output / "cleaned_batting.csv", index=False)


# 2. Clean team scores
team_file = data / "Team records" / "Highest totals.csv"
teams = pd.read_csv(team_file)

score_parts = teams["Score"].astype("string").str.extract(
    r"^\s*(\d+)\s*/\s*(\d+)\s*$"
)

teams["Runs_Clean"] = pd.to_numeric(score_parts[0], errors="coerce")
teams["Wickets"] = pd.to_numeric(score_parts[1], errors="coerce")

teams["Match Date Clean"] = pd.to_datetime(
    teams["Match Date"],
    format="%d %b %Y",
    errors="coerce"
)

teams.to_csv(output / "cleaned_team_scores.csv", index=False)


# 3. Show results
print("CLEANING COMPLETED SUCCESSFULLY!")

print("\nSaved files:")
print("1. cleaned_batting.csv")
print("2. cleaned_team_scores.csv")

print("\nInvalid team scores:", teams["Runs_Clean"].isna().sum())
print("Invalid wickets:", teams["Wickets"].isna().sum())
print("Invalid dates:", teams["Match Date Clean"].isna().sum())

print("\nOutput folder:", output)
