
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = (
    data / "Bowling records"
    / "Best bowling figures in an innings in PSL.csv"
)

bowling = pd.read_csv(file)

numeric_columns = [
    "Overs", "Mdns", "Runs", "Wkts", "Econ"
]

for col in numeric_columns:
    bowling[col + "_Clean"] = pd.to_numeric(
        bowling[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

bowling.to_csv(
    output / "cleaned_best_bowling.csv",
    index=False
)

print("BEST BOWLING CLEANING COMPLETED!")

print("\nTop 10 bowling figures:")
print(
    bowling[
        ["Player", "Wkts", "Runs", "Wkts_Clean", "Runs_Clean"]
    ].head(10)
)

print("\nSaved: cleaned_best_bowling.csv")
