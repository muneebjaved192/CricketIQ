
from pathlib import Path
import json
import os
import glob
import pandas as pd

# JSON dataset folder
folder = str(Path(__file__).resolve().parents[1] / "dataset" / "psl_match_data")

# Output CSV path
output = str(Path(__file__).resolve().parents[1] / "dataset" / "cleaned" / "psl_matches.csv")

files = glob.glob(os.path.join(folder, "*.json"))

matches = []

for file_path in files:

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    info = data.get("info", {})

    # Basic match information
    dates = info.get("dates", [])
    teams = info.get("teams", [])

    toss = info.get("toss", {})
    outcome = info.get("outcome", {})

    match = {
        "Match_ID": os.path.splitext(os.path.basename(file_path))[0],

        "Date": dates[0] if dates else None,

        "Season": info.get("season"),

        "Team1": teams[0] if len(teams) > 0 else None,

        "Team2": teams[1] if len(teams) > 1 else None,

        "Venue": info.get("venue"),

        "Toss_Winner": toss.get("winner"),

        "Toss_Decision": toss.get("decision"),

        "Match_Winner": outcome.get("winner") or outcome.get("eliminator"),

        "Outcome_Method": outcome.get("method")
    }

    matches.append(match)

# Create DataFrame
df = pd.DataFrame(matches)

# Convert date into datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Sort matches by date
df = df.sort_values("Date")

# Save CSV
df.to_csv(output, index=False)

print("===== PSL MATCH DATASET CREATED =====")

print("Total matches:", len(df))

print("\nDataset Preview:")
print(df.head(10).to_string(index=False))

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMatches with Winner:", df["Match_Winner"].notna().sum())

print("\nMatches without Winner:", df["Match_Winner"].isna().sum())

print("\nCSV saved successfully at:")
print(output)
