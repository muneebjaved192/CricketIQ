import pandas as pd

from backend.services.data import load_csv


def list_teams():
    matches = load_csv("psl_matches.csv")

    return sorted(
        set(matches["Team1"].dropna()) |
        set(matches["Team2"].dropna())
    )


def team_statistics():
    matches = load_csv("psl_matches.csv")
    results = []

    for team in list_teams():
        played = int(((matches["Team1"] == team) | (matches["Team2"] == team)).sum())
        won = int((matches["Match_Winner"] == team).sum())

        results.append({
            "team": team,
            "matches_played": played,
            "matches_won": won,
            "win_rate": round(won / played * 100, 2) if played > 0 else 0
        })

    return results


def _top_players(filename, rank_column, columns, limit):
    players = load_csv(filename)
    players[rank_column] = pd.to_numeric(players[rank_column], errors="coerce")

    return (
        players.nlargest(limit, rank_column)[columns]
        .fillna(0)
        .to_dict(orient="records")
    )


def top_run_scorers(limit):
    return _top_players(
        "cleaned_batting_runs.csv",
        "Runs_Clean",
        ["Player", "Runs_Clean", "Mat_Clean", "Ave", "SR_Clean"],
        limit
    )


def top_wicket_takers(limit):
    return _top_players(
        "cleaned_bowling.csv",
        "Wkts_Clean",
        ["Player", "Wkts_Clean", "Mat_Clean", "Econ_Clean", "Ave_Clean"],
        limit
    )


def recent_matches(limit):
    matches = load_csv("psl_matches.csv")
    total = len(matches)
    matches["Date"] = pd.to_datetime(matches["Date"], errors="coerce")

    recent = matches.sort_values("Date", ascending=False).head(limit).copy()
    recent["Date"] = recent["Date"].dt.strftime("%Y-%m-%d")

    return recent.fillna("").to_dict(orient="records"), total
