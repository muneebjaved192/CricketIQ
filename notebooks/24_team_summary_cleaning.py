
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Team records" / "Result summary of teams.csv"

teams = pd.read_csv(file)

numeric_columns = [
    "Mat", "Won", "Lost", "Draw", "Tied",
    "Tie+W", "Tie+L", "NR", "W/L", "%W", "%L", "%D", "%"
]

for col in numeric_columns:
    teams[col + "_Clean"] = pd.to_numeric(
        teams[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

teams.to_csv(
    output / "cleaned_team_summary.csv",
    index=False
)

print("TEAM SUMMARY CLEANING COMPLETED!")

print("\nTeam performance:")
print(
    teams[
        ["Team", "Mat", "Won", "Lost", "Won_Clean", "Lost_Clean"]
    ]
)

print("\nSaved: cleaned_team_summary.csv")
