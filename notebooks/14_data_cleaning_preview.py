
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent
data = root / "dataset" / "Pakistan Super League Datasets"

# 1. Batting records
file = data / "Batting records" / "Highest individual score.csv"
batting = pd.read_csv(file)

batting["Not_Out"] = batting["Runs"].astype(str).str.endswith("*")

batting["Runs_Clean"] = pd.to_numeric(
    batting["Runs"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

print("\n--- BATTING CLEANING PREVIEW ---")
print(batting[["Player", "Runs", "Runs_Clean", "Not_Out"]].head(10))


# 2. Team scores
file = data / "Team records" / "Highest totals.csv"
teams = pd.read_csv(file)

# Split scores safely
score_parts = teams["Score"].astype("string").str.extract(
    r"^\s*(\d+)\s*/\s*(\d+)\s*$"
)

teams["Runs_Clean"] = pd.to_numeric(score_parts[0], errors="coerce")
teams["Wickets"] = pd.to_numeric(score_parts[1], errors="coerce")

# Convert dates
teams["Match Date Clean"] = pd.to_datetime(
    teams["Match Date"],
    format="%d %b %Y",
    errors="coerce"
)

print("\n--- TEAM SCORE CLEANING PREVIEW ---")
print(
    teams[
        ["Team", "Score", "Runs_Clean", "Wickets", "Match Date Clean"]
    ].head(10)
)

print("\nMissing or invalid scores:", teams["Runs_Clean"].isna().sum())
print("Missing or invalid wickets:", teams["Wickets"].isna().sum())
print("Invalid dates:", teams["Match Date Clean"].isna().sum())

print("\nCLEANING PREVIEW COMPLETED!")
