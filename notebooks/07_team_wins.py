from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Team records" / "Result summary of teams.csv")

df = pd.read_csv(file_path)

# Convert Won column into numeric
df["Won"] = pd.to_numeric(df["Won"], errors="coerce")

# Sort teams by total wins
teams = df.sort_values("Won", ascending=False)

print("\nPSL TEAM WINS COMPARISON\n")

for i, (_, row) in enumerate(teams.iterrows(), start=1):
    print(f"{i}. {row['Team']} - {row['Won']} wins")

# Create chart
plt.figure(figsize=(10, 6))

plt.barh(teams["Team"], teams["Won"])

plt.title("PSL Team Wins Comparison")
plt.xlabel("Total Matches Won")
plt.ylabel("Teams")
plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    str(Path(__file__).resolve().parents[1] / "notebooks" / "charts" / "psl_team_wins_comparison.png"),
    dpi=300
)

plt.show()