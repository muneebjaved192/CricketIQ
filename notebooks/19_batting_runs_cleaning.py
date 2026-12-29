
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Batting records" / "Most runs by a player.csv"

batting = pd.read_csv(file)

numeric_columns = [
    "Mat", "Inns", "NO", "Runs", "BF",
    "SR", "100", "50", "0", "4s"
]

for col in numeric_columns:
    batting[col + "_Clean"] = pd.to_numeric(
        batting[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

# Clean high score and preserve not-out information
batting["HS_Not_Out"] = (
    batting["HS"].astype(str).str.endswith("*")
)

batting["HS_Clean"] = pd.to_numeric(
    batting["HS"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

batting.to_csv(
    output / "cleaned_batting_runs.csv",
    index=False
)

print("BATTING RUNS CLEANING COMPLETED!")

print("\nTop 10 run scorers:")
print(
    batting[
        ["Player", "Runs", "Runs_Clean", "HS", "HS_Clean"]
    ].head(10)
)

print("\nSaved: cleaned_batting_runs.csv")
