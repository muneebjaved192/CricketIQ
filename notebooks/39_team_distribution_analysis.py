
from pathlib import Path
import pandas as pd

print("Loading PSL match dataset...")

# Load complete match dataset
df = pd.read_csv(str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv"))

# Remove matches without a winner
df = df.dropna(subset=["Match_Winner"]).copy()

# Convert dates
df["Date"] = pd.to_datetime(df["Date"])

# Get all teams
all_teams = sorted(
    set(df["Team1"].dropna().unique())
    | set(df["Team2"].dropna().unique())
)

print("\n===== PSL TEAM DISTRIBUTION =====")

team_data = []

for team in all_teams:

    # Matches played by this team
    team_matches = df[
        (df["Team1"] == team) |
        (df["Team2"] == team)
    ]

    # Matches won by this team
    wins = df[df["Match_Winner"] == team]

    # First and last match
    first_match = team_matches["Date"].min()
    last_match = team_matches["Date"].max()

    team_data.append({
        "Team": team,
        "Matches_Played": len(team_matches),
        "Matches_Won": len(wins),
        "Win_Rate": round(
            len(wins) / len(team_matches) * 100, 2
        ),
        "First_Match": first_match.date(),
        "Last_Match": last_match.date()
    })

# Create summary table
summary = pd.DataFrame(team_data)

summary = summary.sort_values(
    by="Matches_Played",
    ascending=False
)

print(summary.to_string(index=False))

# Check seasons
print("\n===== TEAM SEASON PARTICIPATION =====")

for team in all_teams:

    team_matches = df[
        (df["Team1"] == team) |
        (df["Team2"] == team)
    ]

    seasons = sorted(
        team_matches["Season"].dropna().unique()
    )

    print(f"\n{team}")
    print("Seasons:", ", ".join(map(str, seasons)))

# Save report
summary.to_csv(
    "team_distribution_report.csv",
    index=False
)

print("\nReport saved successfully!")
print("File: team_distribution_report.csv")
