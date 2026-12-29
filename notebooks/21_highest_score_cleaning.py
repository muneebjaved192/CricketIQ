
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Batting records" / "Highest individual score.csv"

scores = pd.read_csv(file)

# Preserve not-out information
scores["Not_Out"] = (
    scores["Runs"].astype(str).str.endswith("*")
)

# Clean numeric columns
scores["Runs_Clean"] = pd.to_numeric(
    scores["Runs"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

numeric_columns = ["Mins", "Balls", "4s", "6s", "SR"]

for col in numeric_columns:
    scores[col + "_Clean"] = pd.to_numeric(
        scores[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

scores.to_csv(
    output / "cleaned_highest_scores.csv",
    index=False
)

print("HIGHEST SCORE CLEANING COMPLETED!")

print("\nTop 10 individual scores:")
print(
    scores[
        ["Player", "Runs", "Runs_Clean", "Not_Out"]
    ].head(10)
)

print("\nSaved: cleaned_highest_scores.csv")
