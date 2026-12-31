import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend.services import chat
from backend.services.data import load_csv

client = TestClient(app)

MATCH = {
    "Team1": "Karachi Kings",
    "Team2": "Lahore Qalandars",
    "Venue": "Gaddafi Stadium, Lahore",
    "Toss_Winner": "Karachi Kings",
    "Toss_Decision": "field",
    "Season": "2026"
}


@pytest.mark.parametrize(
    "path",
    ["/", "/health", "/teams", "/team-stats", "/top-run-scorers", "/top-wicket-takers", "/matches"]
)
def test_get_endpoints(path):
    assert client.get(path).status_code == 200


def test_matches_reports_full_total():
    body = client.get("/matches?limit=5").json()
    assert body["total_matches_returned"] == 5
    assert body["total_matches"] > 5


def test_matches_can_return_every_record():
    body = client.get("/matches?limit=1000").json()
    assert body["total_matches_returned"] == body["total_matches"]


def test_player_rankings_include_recent_seasons():
    batter = client.get("/top-run-scorers?limit=1").json()["top_run_scorers"][0]
    bowler = client.get("/top-wicket-takers?limit=1").json()["top_wicket_takers"][0]
    assert batter["Runs_Clean"] == 4380
    assert bowler["Wkts_Clean"] == 140


def test_limit_is_validated():
    assert client.get("/top-run-scorers?limit=0").status_code == 422


def test_prediction_scores_add_up():
    body = client.post("/predict", json=MATCH).json()
    assert body["predicted_winner"] in (MATCH["Team1"], MATCH["Team2"])
    assert body["team1_relative_score"] + body["team2_relative_score"] == pytest.approx(100, abs=0.02)


def test_prediction_rejects_same_team():
    payload = {**MATCH, "Team2": MATCH["Team1"]}
    assert client.post("/predict", json=payload).status_code == 400


def test_prediction_does_not_depend_on_team_order():
    first = client.post("/predict", json=MATCH).json()
    swapped = {**MATCH, "Team1": MATCH["Team2"], "Team2": MATCH["Team1"]}
    second = client.post("/predict", json=swapped).json()
    assert first["predicted_winner"] == second["predicted_winner"]
    assert first["team1_relative_score"] == second["team2_relative_score"]


def test_super_over_matches_have_a_winner():
    matches = load_csv("psl_matches.csv")
    super_overs = matches[matches["Match_ID"].isin([1128829, 1128841, 1211672, 1293029])]
    assert super_overs["Match_Winner"].notna().all()


def test_prediction_rejects_unknown_toss_decision():
    assert client.post("/predict", json={**MATCH, "Toss_Decision": "swim"}).status_code == 422


def test_chat_rejects_very_long_question():
    assert client.post("/chat", json={"question": "a" * 1001}).status_code == 422


def test_chat_rejects_empty_question():
    assert client.post("/chat", json={"question": "  "}).status_code == 400


def test_chat_without_api_key(monkeypatch):
    monkeypatch.setattr(chat, "groq_client", None)
    response = client.post("/chat", json={"question": "Which team has the most wins?"})
    assert response.status_code == 503
