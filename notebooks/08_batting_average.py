from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Batting records" / "Most runs by a player.csv")

df = pd.read_csv(file_path)

# Convert batting average into numeric
df["Ave"] = pd.to_numeric(df["Ave"], errors="coerce")

# Select top 10 batting averages
top10 = df.nlargest(10, "Ave")

print("\nTOP 10 PLAYERS BY BATTING AVERAGE IN PSL\n")

for i, (_, row) in enumerate(top10.iterrows(), start=1):
    print(f"{i}. {row['Player']} - Average: {row['Ave']}")

# Create chart
plt.figure(figsize=(12, 6))

plt.bar(top10["Player"], top10["Ave"])

plt.title("Top 10 Players by Batting Average in PSL")
plt.xlabel("Players")
plt.ylabel("Batting Average")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    str(Path(__file__).resolve().parents[1] / "notebooks" / "charts" / "top_10_batting_average.png"),
    dpi=300
)

plt.show()