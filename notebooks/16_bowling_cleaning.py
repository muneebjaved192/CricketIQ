
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = data / "Bowling records" / "Most wickets in PSL.csv"

bowling = pd.read_csv(file)

# Convert numeric columns
numeric_columns = [
    "Mat", "Inns", "Balls", "Runs", "Wkts",
    "Mdns", "Ave", "Econ", "SR", "4", "5"
]

for col in numeric_columns:
    bowling[col + "_Clean"] = pd.to_numeric(
        bowling[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

# Save cleaned file
bowling.to_csv(output / "cleaned_bowling.csv", index=False)

print("BOWLING CLEANING COMPLETED!")
print("\nTop 10 wicket takers:")
print(bowling[["Player", "Wkts", "Wkts_Clean"]].head(10))

print("\nSaved: cleaned_bowling.csv")
