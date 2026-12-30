
from pathlib import Path
import pandas as pd
import os

base_path = str(Path(__file__).resolve().parents[1])

files = [
    "Team records/Highest totals.csv",
    "Team records/Lowest totals.csv",
    "Team records/Result summary of teams.csv",
    "Timeline data/Most match wins in PSL.csv"
]

dataset_folder = os.path.join(
    base_path,
    "dataset",
    "Pakistan Super League Datasets"
)

for file in files:
    path = os.path.join(dataset_folder, file)

    df = pd.read_csv(path)

    print("\n" + "=" * 60)
    print("FILE:", file)
    print("=" * 60)

    print("Columns:", df.columns.tolist())
    print("Rows:", len(df))

    print("\nFirst 3 rows:")
    print(df.head(3).to_string(index=False))
