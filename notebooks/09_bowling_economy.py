from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Bowling records" / "Most wickets in PSL.csv")

df = pd.read_csv(file_path)

# Convert economy rate into numeric
df["Econ"] = pd.to_numeric(df["Econ"], errors="coerce")

# Select 10 lowest economy rates
top10 = df.nsmallest(10, "Econ")

print("\nTOP 10 BOWLERS BY ECONOMY RATE IN PSL\n")

for i, (_, row) in enumerate(top10.iterrows(), start=1):
    print(f"{i}. {row['Player']} - Economy: {row['Econ']}")

# Create chart
plt.figure(figsize=(12, 6))

plt.bar(top10["Player"], top10["Econ"])

plt.title("Top 10 Bowlers by Economy Rate in PSL")
plt.xlabel("Players")
plt.ylabel("Economy Rate")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    str(Path(__file__).resolve().parents[1] / "notebooks" / "charts" / "top_10_bowling_economy.png"),
    dpi=300
)

plt.show()