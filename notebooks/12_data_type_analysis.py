
import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

dataset_folder = (
    project_root / "dataset" / "Pakistan Super League Datasets"
)

csv_files = list(dataset_folder.rglob("*.csv"))

print("=" * 60)
print("CRICKETIQ - DATA TYPES ANALYSIS")
print("=" * 60)

for file in csv_files:
    df = pd.read_csv(file)

    print("\nFILE:", file.name)
    print("-" * 60)

    print("Column Data Types:")
    print(df.dtypes)

    print("\nText/Object Columns:")
    object_columns = df.select_dtypes(include="object").columns.tolist()

    if object_columns:
        for column in object_columns:
            print(f"- {column}")
    else:
        print("No text columns found.")

print("\nDATA TYPES ANALYSIS COMPLETED!")
