from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Team records" / "Highest totals.csv")

df = pd.read_csv(file_path)

# Score column se sirf runs extract karna
df["Total Runs"] = df["Score"].astype(str).str.split("/").str[0]

df["Total Runs"] = pd.to_numeric(df["Total Runs"], errors="coerce")

# Highest 10 team scores
top10 = df.nlargest(10, "Total Runs")

print("\nTOP 10 HIGHEST TEAM TOTALS IN PSL\n")

for i, (_, row) in enumerate(top10.iterrows(), start=1):
    print(f"{i}. {row['Team']} - {row['Score']} runs - {row['Ground']}")

# Create chart
plt.figure(figsize=(12, 6))

plt.bar(top10["Team"], top10["Total Runs"])

plt.title("Top 10 Highest Team Totals in PSL")
plt.xlabel("Teams")
plt.ylabel("Total Runs")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    str(Path(__file__).resolve().parents[1] / "notebooks" / "charts" / "top_10_highest_team_totals.png"),
    dpi=300
)

plt.show()