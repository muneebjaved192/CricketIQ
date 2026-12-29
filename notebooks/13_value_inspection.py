
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent
data = root / "dataset" / "Pakistan Super League Datasets"

files_to_check = {
    "Batting records/Highest individual score.csv": ["Runs", "Mins", "6s"],
    "Batting records/Most runs by a player.csv": ["NO", "HS", "100", "50", "0"],
    "Bowling records/Most wickets in PSL.csv": ["Mdns", "BBI", "4", "5"],
    "Fielding records/Most dismissals by a Wicket-keeper in PSL.csv": ["Dis", "Ct", "St"],
    "Team records/Highest totals.csv": ["Score", "Match Date"],
}

for filename, columns in files_to_check.items():
    df = pd.read_csv(data / filename)

    print("\nFILE:", filename)

    for col in columns:
        print(f"\n{col}:")
        print(df[col].dropna().astype(str).unique()[:10])

print("\nVALUE INSPECTION COMPLETED!")
