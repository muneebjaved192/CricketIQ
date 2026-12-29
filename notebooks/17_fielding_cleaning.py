
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Fielding records" / "Most catches in PSL.csv"

fielding = pd.read_csv(file)

numeric_columns = [
    "Mat", "Inns", "Ct", "Max", "Ct/Inn"
]

for col in numeric_columns:
    fielding[col + "_Clean"] = pd.to_numeric(
        fielding[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

fielding.to_csv(
    output / "cleaned_fielding.csv",
    index=False
)

print("FIELDING CLEANING COMPLETED!")

print("\nTop 10 players by catches:")
print(fielding[["Player", "Ct", "Ct_Clean"]].head(10))

print("\nSaved: cleaned_fielding.csv")

