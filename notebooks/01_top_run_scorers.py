
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import os

# Project paths
base_path = str(Path(__file__).resolve().parents[1])

file_path = os.path.join(
    base_path,
    "dataset",
    "Pakistan Super League Datasets",
    "Batting records",
    "Most runs by a player.csv"
)

output_folder = os.path.join(
    base_path, "notebooks", "charts"
)

os.makedirs(output_folder, exist_ok=True)

# Read dataset
df = pd.read_csv(file_path)

# Clean Runs column
df["Runs_Clean"] = pd.to_numeric(
    df["Runs"].astype(str).str.replace("*", "", regex=False),
    errors="coerce"
)

# Select Top 10 players
top10 = df.nlargest(10, "Runs_Clean").sort_values(
    "Runs_Clean"
)

# Create chart
plt.figure(figsize=(10, 6))
plt.barh(top10["Player"], top10["Runs_Clean"])

plt.title("Top 10 PSL Run Scorers")
plt.xlabel("Total Runs")
plt.ylabel("Player")
plt.tight_layout()

# Save chart
output_path = os.path.join(
    output_folder, "top_10_run_scorers.png"
)

plt.savefig(output_path, dpi=300)
plt.close()

print("Top 10 Run Scorers chart saved successfully!")
print(top10[["Player", "Runs_Clean"]].to_string(index=False))
