import collections
import importlib.util
import sys
from pathlib import Path

NOTEBOOKS = Path(__file__).resolve().parent
MIN_INNINGS = 10
MIN_BALLS = 300


def load_player_stats():
    spec = importlib.util.spec_from_file_location("player_stats", NOTEBOOKS / "50_player_stats_from_matches.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def collect(matches, rules):
    players = collections.defaultdict(collections.Counter)
    names, figures, totals = {}, [], []
    wins = collections.Counter()

    for match in matches:
        info = match["info"]
        ids = info["registry"]["people"]
        outcome = info.get("outcome", {})
        winner = outcome.get("winner") or outcome.get("eliminator")

        if winner:
            wins[winner] += 1

        for number, innings in enumerate(match.get("innings", [])):
            if innings.get("super_over"):
                continue

            spell = collections.defaultdict(lambda: [0, 0])
            batted = set()
            total = wickets = 0

            for over in innings["overs"]:
                for ball in over["deliveries"]:
                    extras = ball.get("extras", {})
                    batter, bowler = ids[ball["batter"]], ids[ball["bowler"]]
                    names[batter], names[bowler] = ball["batter"], ball["bowler"]
                    batted.update((batter, ids[ball["non_striker"]]))

                    runs = ball["runs"]["batter"]
                    conceded = runs + extras.get("wides", 0) + extras.get("noballs", 0)
                    total += ball["runs"]["total"]

                    players[batter]["runs"] += runs
                    players[batter]["sixes"] += runs == 6 and not ball["runs"].get("non_boundary")
                    players[bowler]["conceded"] += conceded
                    players[bowler]["bowled"] += "wides" not in extras and "noballs" not in extras
                    spell[bowler][1] += conceded

                    for wicket in ball.get("wickets", []):
                        if wicket["kind"] not in rules.NOT_OUT:
                            players[ids[wicket["player_out"]]]["outs"] += 1
                            wickets += 1

                        if wicket["kind"] not in rules.NOT_BOWLER_WICKET:
                            players[bowler]["wickets"] += 1
                            spell[bowler][0] += 1

            for player in batted:
                players[player]["innings"] += 1

            for bowler, (taken, conceded) in spell.items():
                figures.append((-taken, conceded, info["dates"][0], names[bowler]))

            totals.append((total, wickets, innings["team"], info["dates"][0]))

    return players, names, figures, totals, wins


def show(title, rows):
    print(f"\n{title}")

    for label, value in rows:
        print(f"  {label:<26} {value}")


def ranking(players, names, value, minimum=lambda record: True, lowest=False, count=3):
    rows = [(names[key], value(record)) for key, record in players.items() if key in names and minimum(record)]
    return sorted(rows, key=lambda row: row[1], reverse=not lowest)[:count]


def main():
    try:
        rules = load_player_stats()
        players, names, figures, totals, wins = collect(rules.load_matches(), rules)
    except (OSError, ImportError, KeyError, ValueError) as error:
        sys.exit(f"Could not calculate statistics: {error}")

    show("Top run scorers", ranking(players, names, lambda p: p["runs"]))
    show("Top wicket takers", ranking(players, names, lambda p: p["wickets"]))
    show("Most sixes", ranking(players, names, lambda p: p["sixes"]))
    show("Best bowling figures", [(name, f"{-taken}/{conceded}") for taken, conceded, _, name in sorted(figures)[:3]])
    show("Highest team totals", [(team, f"{runs}/{out}") for runs, out, team, _ in sorted(totals, reverse=True)[:3]])
    show("Lowest all-out team totals", [(team, runs) for runs, out, team, _ in sorted(t for t in totals if t[1] >= 10)[:3]])
    show("Team wins", wins.most_common())
    show(
        f"Highest batting averages (at least {MIN_INNINGS} innings)",
        ranking(players, names, lambda p: round(p["runs"] / p["outs"], 2), lambda p: p["innings"] >= MIN_INNINGS and p["outs"]),
    )
    show(
        f"Best bowling economy (at least {MIN_BALLS // 6} overs)",
        ranking(players, names, lambda p: round(p["conceded"] / p["bowled"] * 6, 2), lambda p: p["bowled"] >= MIN_BALLS, lowest=True),
    )


if __name__ == "__main__":
    main()
