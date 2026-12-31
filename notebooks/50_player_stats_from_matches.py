import glob
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MATCH_DIR = ROOT / "dataset" / "psl_match_data"
OUTPUT_DIR = ROOT / "dataset" / "cleaned"

TEAM_CODES = {
    "Hyderabad Kingsmen": "HK",
    "Islamabad United": "IU",
    "Karachi Kings": "KK",
    "Lahore Qalandars": "LQ",
    "Multan Sultans": "MS",
    "Peshawar Zalmi": "PZ",
    "Quetta Gladiators": "QG",
    "Rawalpindiz": "RWP",
}

NOT_OUT = {"retired hurt", "retired not out"}
NOT_BOWLER_WICKET = {"run out", "retired hurt", "retired not out", "retired out", "obstructing the field"}


def load_matches():
    matches = []

    for file_path in glob.glob(str(MATCH_DIR / "*.json")):
        try:
            with open(file_path, "r", encoding="utf-8") as handle:
                matches.append(json.load(handle))
        except (OSError, ValueError) as error:
            raise SystemExit(f"Could not read {file_path}: {error}")

    return sorted(matches, key=lambda match: match["info"]["dates"][0])


def new_player():
    return {
        "name": "", "teams": set(), "matches": 0,
        "runs": 0, "balls": 0, "outs": 0,
        "wickets": 0, "bowled": 0, "conceded": 0,
    }


def collect(matches):
    players = {}

    for match in matches:
        info = match["info"]
        ids = info["registry"]["people"]

        def player(name):
            record = players.setdefault(ids.get(name, name), new_player())
            record["name"] = name
            return record

        for team, squad in info["players"].items():
            for name in squad:
                record = player(name)
                record["matches"] += 1
                record["teams"].add(TEAM_CODES.get(team, team))

        for innings in match.get("innings", []):
            if innings.get("super_over"):
                continue

            for over in innings["overs"]:
                for ball in over["deliveries"]:
                    extras = ball.get("extras", {})
                    batter = player(ball["batter"])
                    bowler = player(ball["bowler"])

                    batter["runs"] += ball["runs"]["batter"]
                    batter["balls"] += "wides" not in extras

                    bowler["bowled"] += "wides" not in extras and "noballs" not in extras
                    bowler["conceded"] += ball["runs"]["batter"] + extras.get("wides", 0) + extras.get("noballs", 0)

                    for wicket in ball.get("wickets", []):
                        if wicket["kind"] not in NOT_OUT:
                            player(wicket["player_out"])["outs"] += 1

                        if wicket["kind"] not in NOT_BOWLER_WICKET:
                            bowler["wickets"] += 1

    return players.values()


def label(record):
    return f"{record['name']} ({'/'.join(sorted(record['teams']))})"


def ratio(top, bottom, scale=1):
    return round(top / bottom * scale, 2) if bottom else None


def batting_table(players):
    rows = [
        {
            "Player": label(p),
            "Runs_Clean": p["runs"],
            "Mat_Clean": p["matches"],
            "Ave": ratio(p["runs"], p["outs"]),
            "SR_Clean": ratio(p["runs"], p["balls"], 100),
        }
        for p in players if p["balls"]
    ]

    return pd.DataFrame(rows).sort_values(["Runs_Clean", "Mat_Clean", "Player"], ascending=[False, True, True])


def bowling_table(players):
    rows = [
        {
            "Player": label(p),
            "Wkts_Clean": p["wickets"],
            "Mat_Clean": p["matches"],
            "Econ_Clean": ratio(p["conceded"], p["bowled"], 6),
            "Ave_Clean": ratio(p["conceded"], p["wickets"]),
        }
        for p in players if p["bowled"]
    ]

    return pd.DataFrame(rows).sort_values(["Wkts_Clean", "Mat_Clean", "Player"], ascending=[False, True, True])


def main():
    players = collect(load_matches())

    try:
        batting_table(players).to_csv(OUTPUT_DIR / "player_batting.csv", index=False)
        bowling_table(players).to_csv(OUTPUT_DIR / "player_bowling.csv", index=False)
    except OSError as error:
        raise SystemExit(f"Could not save player statistics: {error}")

    print("Player statistics saved to", OUTPUT_DIR)


if __name__ == "__main__":
    main()
