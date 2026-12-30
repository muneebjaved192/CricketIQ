from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Bowling records" / "Best bowling figures in an innings in PSL.csv")

df = pd.read_csv(file_path)

df["Wkts"] = pd.to_numeric(df["Wkts"], errors="coerce")

top10 = df.nlargest(10, "Wkts")

print("\nTOP 10 BEST BOWLING FIGURES IN PSL\n")

for i, (_, row) in enumerate(top10.iterrows(), start=1):
    print(f"{i}. {row['Player']} - {row['Wkts']} wickets - {row['Runs']} runs")

plt.figure(figsize=(12, 6))

plt.bar(top10["Player"], top10["Wkts"])

plt.title("Top 10 Best Bowling Figures in PSL")
plt.xlabel("Players")
plt.ylabel("Wickets")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    str(Path(__file__).resolve().parents[1] / "notebooks" / "charts" / "top_10_bowling_figures.png"),
    dpi=300
)

plt.show()