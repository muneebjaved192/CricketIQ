from fastapi import APIRouter, Query

from backend.services import statistics

router = APIRouter(tags=["Statistics"])

Limit = Query(default=10, ge=1, le=100)
MatchLimit = Query(default=10, ge=1, le=1000)


@router.get("/teams")
def get_teams():
    teams = statistics.list_teams()
    return {"total_teams": len(teams), "teams": teams}


@router.get("/team-stats")
def get_team_stats():
    return {"team_statistics": statistics.team_statistics()}


@router.get("/top-run-scorers")
def get_top_run_scorers(limit: int = Limit):
    players = statistics.top_run_scorers(limit)
    return {"total_players": len(players), "top_run_scorers": players}


@router.get("/top-wicket-takers")
def get_top_wicket_takers(limit: int = Limit):
    players = statistics.top_wicket_takers(limit)
    return {"total_players": len(players), "top_wicket_takers": players}


@router.get("/matches")
def get_matches(limit: int = MatchLimit):
    records, total = statistics.recent_matches(limit)
    return {"total_matches_returned": len(records), "total_matches": total, "matches": records}
