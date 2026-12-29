
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

data = root / "dataset" / "Pakistan Super League Datasets"
output = root / "dataset" / "cleaned"

file = (
    data / "Fielding records"
    / "Most dismissals by a Wicket-keeper in PSL.csv"
)

wicketkeeper = pd.read_csv(file)

numeric_columns = [
    "Mat", "Inns", "Dis", "Ct", "St",
    "Max Dis Inns", "Dis/Inn"
]

for col in numeric_columns:
    wicketkeeper[col + "_Clean"] = pd.to_numeric(
        wicketkeeper[col].astype(str).replace("-", pd.NA),
        errors="coerce"
    )

wicketkeeper.to_csv(
    output / "cleaned_wicketkeeper.csv",
    index=False
)

print("WICKETKEEPER CLEANING COMPLETED!")

print("\nTop 10 wicket-keepers:")
print(
    wicketkeeper[
        ["Player", "Dis", "Dis_Clean"]
    ].head(10)
)

print("\nSaved: cleaned_wicketkeeper.csv")

