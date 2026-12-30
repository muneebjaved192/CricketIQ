import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend.services import chat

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


def test_limit_is_validated():
    assert client.get("/top-run-scorers?limit=0").status_code == 422


def test_prediction_scores_add_up():
    body = client.post("/predict", json=MATCH).json()
    assert body["predicted_winner"] in (MATCH["Team1"], MATCH["Team2"])
    assert body["team1_relative_score"] + body["team2_relative_score"] == pytest.approx(100, abs=0.02)


def test_prediction_rejects_same_team():
    payload = {**MATCH, "Team2": MATCH["Team1"]}
    assert client.post("/predict", json=payload).status_code == 400


def test_chat_rejects_empty_question():
    assert client.post("/chat", json={"question": "  "}).status_code == 400


def test_chat_without_api_key(monkeypatch):
    monkeypatch.setattr(chat, "groq_client", None)
    response = client.post("/chat", json={"question": "Which team has the most wins?"})
    assert response.status_code == 503
