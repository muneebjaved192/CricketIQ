from pathlib import Path
import pandas as pd

file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Batting records" / "Most sixes in PSL history.csv")

df = pd.read_csv(file_path)

df["6s"] = pd.to_numeric(df["6s"], errors="coerce")

top10 = df.nlargest(10, "6s")

print("\nTOP 10 SIX HITTERS IN PSL HISTORY\n")

for i, (_, row) in enumerate(top10.iterrows(), start=1):
    print(f"{i}. {row['Player']} - {row['6s']} sixes")