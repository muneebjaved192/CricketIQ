
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Team records" / "Lowest totals.csv"

teams = pd.read_csv(file)

# Accept both formats: 59 and 98/9
score_parts = teams["Score"].astype("string").str.extract(
    r"^\s*(\d+)(?:\s*/\s*(\d+))?\s*$"
)

teams["Runs_Clean"] = pd.to_numeric(
    score_parts[0], errors="coerce"
).astype("Int64")

teams["Wickets"] = pd.to_numeric(
    score_parts[1], errors="coerce"
).astype("Int64")

# Clean overs and run rate
for col in ["Overs", "RR"]:
    teams[col + "_Clean"] = pd.to_numeric(
        teams[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

# Clean match dates
teams["Match Date Clean"] = pd.to_datetime(
    teams["Match Date"],
    format="%d %b %Y",
    errors="coerce"
)

# Save cleaned data
teams.to_csv(
    output / "cleaned_lowest_totals.csv",
    index=False
)

print("LOWEST TOTALS CLEANING COMPLETED!")

print("\nTop 10 lowest totals:")
print(
    teams[
        ["Team", "Score", "Runs_Clean", "Wickets", "Ground"]
    ].head(10)
)

print("\nInvalid scores:", teams["Runs_Clean"].isna().sum())
print("Wickets not available:", teams["Wickets"].isna().sum())
print("Invalid dates:", teams["Match Date Clean"].isna().sum())

print("\nSaved: cleaned_lowest_totals.csv")
