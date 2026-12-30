
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read dataset
file_path = str(Path(__file__).resolve().parents[1] / "dataset" / "Pakistan Super League Datasets" / "Timeline data" / "Most match wins in PSL.csv")

df = pd.read_csv(file_path)

# Step 2: Team names
teams = [
    "Quetta",
    "Karachi",
    "Peshawar",
    "Islamabad",
    "Lahore",
    "Multan"
]

# Step 3: Create line chart
plt.figure(figsize=(14, 7))

for team in teams:
    plt.plot(
        range(1, len(df) + 1),
        df[team],
        label=team
    )

# Step 4: Add chart details
plt.title("PSL Teams Cumulative Wins Timeline")
plt.xlabel("Match Number")
plt.ylabel("Total Wins")
plt.legend(title="Teams")
plt.grid(True)

plt.tight_layout()

# Step 5: Save chart
plt.savefig(
    str(Path(__file__).resolve().parents[1] / "notebooks" / "charts" / "psl_cumulative_wins_timeline.png"),
    dpi=300
)

# Step 6: Display chart
plt.show()

# Step 7: Print final team wins
print("\nFINAL CUMULATIVE TEAM WINS\n")

for team in teams:
    print(f"{team}: {df[team].iloc[-1]} wins")
