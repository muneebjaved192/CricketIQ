
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Batting records" / "Most sixes in PSL history.csv"

sixes = pd.read_csv(file)

numeric_columns = [
    "Mat", "Inns", "NO", "Runs", "BF",
    "SR", "100", "50", "0", "4s", "6s"
]

for col in numeric_columns:
    sixes[col + "_Clean"] = pd.to_numeric(
        sixes[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

sixes["HS_Not_Out"] = (
    sixes["HS"].astype(str).str.endswith("*")
)

sixes["HS_Clean"] = pd.to_numeric(
    sixes["HS"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

sixes.to_csv(
    output / "cleaned_sixes.csv",
    index=False
)

print("SIXES CLEANING COMPLETED!")

print("\nTop 10 six hitters:")
print(
    sixes[
        ["Player", "6s", "6s_Clean"]
    ].head(10)
)

print("\nSaved: cleaned_sixes.csv")
