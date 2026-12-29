
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Batting records" / "Most sixes in an innings.csv"

sixes = pd.read_csv(file)

# Preserve not-out information
sixes["Not_Out"] = (
    sixes["Runs"].astype(str).str.endswith("*")
)

# Clean numeric columns
sixes["Runs_Clean"] = pd.to_numeric(
    sixes["Runs"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

for col in ["Mins", "Balls", "4s", "6s", "SR"]:
    sixes[col + "_Clean"] = pd.to_numeric(
        sixes[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

sixes.to_csv(
    output / "cleaned_innings_sixes.csv",
    index=False
)

print("INNINGS SIXES CLEANING COMPLETED!")

print("\nTop 10 six hitters in an innings:")
print(
    sixes[
        ["Player", "Runs", "6s", "Runs_Clean", "6s_Clean"]
    ].head(10)
)

print("\nSaved: cleaned_innings_sixes.csv")
