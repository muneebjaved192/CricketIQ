
import pandas as pd
from pathlib import Path

# Project folder
project_root = Path(__file__).resolve().parent.parent

# Dataset folder
dataset_folder = project_root / "dataset" / "Pakistan Super League Datasets"

csv_files = list(dataset_folder.rglob("*.csv"))

print("=" * 50)
print("CRICKETIQ - DATA QUALITY ANALYSIS")
print("=" * 50)

total_rows = 0
total_columns = 0
total_missing = 0
total_duplicates = 0

for file in csv_files:
    df = pd.read_csv(file)

    rows, columns = df.shape
    missing = df.isnull().sum().sum()
    duplicates = df.duplicated().sum()

    total_rows += rows
    total_columns += columns
    total_missing += missing
    total_duplicates += duplicates

    print("\nFile:", file.name)
    print("Rows:", rows)
    print("Columns:", columns)
    print("Missing Values:", missing)
    print("Duplicate Rows:", duplicates)

print("\n========== OVERALL SUMMARY ==========")
print("Total CSV Files:", len(csv_files))
print("Total Rows:", total_rows)
print("Total Columns:", total_columns)
print("Total Missing Values:", total_missing)
print("Total Duplicate Rows:", total_duplicates)

print("\nDATA QUALITY ANALYSIS COMPLETED!")
