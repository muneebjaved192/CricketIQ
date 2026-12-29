
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Timeline data" / "Most match wins in PSL.csv"

timeline = pd.read_csv(file)

# Rename first column
timeline = timeline.rename(
    columns={"Unnamed: 0": "Match"}
)

# Clean match number
timeline["Match_Number"] = pd.to_numeric(
    timeline["Match"].astype(str).str.extract(r"(\d+)")[0],
    errors="coerce"
).astype("Int64")

# Clean team columns
team_columns = [
    "Quetta", "Karachi", "Peshawar",
    "Islamabad", "Lahore", "Multan"
]

for col in team_columns:
    timeline[col + "_Clean"] = pd.to_numeric(
        timeline[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

timeline.to_csv(
    output / "cleaned_timeline.csv",
    index=False
)

print("TIMELINE CLEANING COMPLETED!")

print("\nFirst 10 matches:")
print(
    timeline[
        ["Match", "Match_Number"] + team_columns
    ].head(10)
)

print("\nSaved: cleaned_timeline.csv")
