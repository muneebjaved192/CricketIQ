
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent
cleaned_folder = root / "dataset" / "cleaned"

files = list(cleaned_folder.glob("*.csv"))

print("===== FINAL CLEANING VERIFICATION =====")

print("\nTotal cleaned CSV files:", len(files))

total_rows = 0
successful_files = 0

for file in sorted(files):
    try:
        df = pd.read_csv(file)

        rows, columns = df.shape

        total_rows += rows
        successful_files += 1

        print(f"\nFile: {file.name}")
        print("Rows:", rows)
        print("Columns:", columns)
        print("Empty file:", df.empty)

    except Exception as e:
        print(f"\nERROR in {file.name}: {e}")

print("\n===== FINAL SUMMARY =====")
print("Total files:", len(files))
print("Successfully opened:", successful_files)
print("Total rows:", total_rows)
print("Unreadable files:", len(files) - successful_files)

print("\nVERIFICATION COMPLETED!")
