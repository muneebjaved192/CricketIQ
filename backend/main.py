
from pathlib import Path

import pandas as pd
import joblib
import os
import pickle
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from sklearn.metrics.pairwise import cosine_similarity

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "dataset" / "cleaned"
# ==============================
# CRICKETIQ RAG CONFIGURATION
# ==============================

# Load environment variables
load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found!")

# Initialize Groq client
groq_client = Groq(api_key=GROQ_API_KEY)

# Load RAG knowledge base
RAG_DB_PATH = BASE_DIR / "rag" / "vector_store" / "cricketiq_tfidf.pkl"

with open(RAG_DB_PATH, "rb") as file:
    knowledge_base = pickle.load(file)

rag_chunks = knowledge_base["chunks"]
rag_vectorizer = knowledge_base["vectorizer"]
rag_vectors = knowledge_base["vectors"]

print("CricketIQ RAG Knowledge Base Loaded Successfully!")

MODEL_PATH = BASE_DIR / "models" / "random_forest_model.joblib"


# ==========================================
# 2. LOAD CSV DATA
# ==========================================

def load_csv(filename):

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    return pd.read_csv(file_path)


# ==========================================
# 3. LOAD RANDOM FOREST MODEL
# ==========================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)

print("Random Forest model loaded successfully!")


# ==========================================
# 4. CREATE FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="CricketIQ API",
    description="PSL Cricket Performance and Match Intelligence",
    version="1.0.0"
)


# ==========================================
# 5. ENABLE CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 6. HOME API
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Welcome to CricketIQ API!",
        "status": "Running Successfully"
    }


# ==========================================
# 7. HEALTH API
# ==========================================

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "project": "CricketIQ"
    }


# ==========================================
# 8. GET ALL PSL TEAMS
# ==========================================

@app.get("/teams")
def get_teams():

    matches = load_csv("psl_matches.csv")

    teams = sorted(
        set(matches["Team1"].dropna()) |
        set(matches["Team2"].dropna())
    )

    return {
        "total_teams": len(teams),
        "teams": teams
    }


# ==========================================
# 9. TEAM STATISTICS
# ==========================================

@app.get("/team-stats")
def get_team_stats():

    matches = load_csv("psl_matches.csv")

    teams = sorted(
        set(matches["Team1"].dropna()) |
        set(matches["Team2"].dropna())
    )

    results = []

    for team in teams:

        played = matches[
            (matches["Team1"] == team) |
            (matches["Team2"] == team)
        ]

        won = matches[
            matches["Match_Winner"] == team
        ]

        total_matches = len(played)
        total_wins = len(won)

        win_rate = (
            round(total_wins / total_matches * 100, 2)
            if total_matches > 0 else 0
        )

        results.append({
            "team": team,
            "matches_played": total_matches,
            "matches_won": total_wins,
            "win_rate": win_rate
        })

    return {
        "team_statistics": results
    }


# ==========================================
# 10. TOP RUN SCORERS
# ==========================================

@app.get("/top-run-scorers")
def get_top_run_scorers(
    limit: int = Query(default=10, ge=1, le=100)
):

    batting = load_csv("cleaned_batting_runs.csv")

    batting["Runs_Clean"] = pd.to_numeric(
        batting["Runs_Clean"],
        errors="coerce"
    )

    top_players = batting.nlargest(
        limit,
        "Runs_Clean"
    )

    players = top_players[
        ["Player", "Runs_Clean", "Mat_Clean", "Ave", "SR_Clean"]
    ].fillna(0).to_dict(orient="records")

    return {
        "total_players": len(players),
        "top_run_scorers": players
    }


# ==========================================
# 11. TOP WICKET TAKERS
# ==========================================

@app.get("/top-wicket-takers")
def get_top_wicket_takers(
    limit: int = Query(default=10, ge=1, le=100)
):

    bowling = load_csv("cleaned_bowling.csv")

    bowling["Wkts_Clean"] = pd.to_numeric(
        bowling["Wkts_Clean"],
        errors="coerce"
    )

    top_players = bowling.nlargest(
        limit,
        "Wkts_Clean"
    )

    players = top_players[
        [
            "Player",
            "Wkts_Clean",
            "Mat_Clean",
            "Econ_Clean",
            "Ave_Clean"
        ]
    ].fillna(0).to_dict(orient="records")

    return {
        "total_players": len(players),
        "top_wicket_takers": players
    }


# ==========================================
# 12. RECENT PSL MATCHES
# ==========================================

@app.get("/matches")
def get_matches(
    limit: int = Query(default=10, ge=1, le=100)
):

    matches = load_csv("psl_matches.csv")

    matches["Date"] = pd.to_datetime(
        matches["Date"],
        errors="coerce"
    )

    recent = matches.sort_values(
        "Date",
        ascending=False
    ).head(limit).copy()

    recent["Date"] = recent["Date"].dt.strftime(
        "%Y-%m-%d"
    )

    records = recent.fillna("").to_dict(
        orient="records"
    )

    return {
        "total_matches_returned": len(records),
        "matches": records
    }


# ==========================================
# 13. PREDICTION REQUEST STRUCTURE
# ==========================================

class MatchPredictionRequest(BaseModel):

    Team1: str
    Team2: str
    Venue: str
    Toss_Winner: str
    Toss_Decision: str
    Season: str


# ==========================================
# 14. RANDOM FOREST MATCH PREDICTION
# ==========================================

@app.post("/predict")
def predict_match(data: MatchPredictionRequest):

    # Check that teams are different
    if data.Team1 == data.Team2:

        raise HTTPException(
            status_code=400,
            detail="Please select two different teams."
        )

    # Check toss winner
    if data.Toss_Winner not in [
        data.Team1,
        data.Team2
    ]:

        raise HTTPException(
            status_code=400,
            detail="Toss winner must be one of the playing teams."
        )

    # Prepare input data
    input_data = pd.DataFrame([{
        "Team1": data.Team1,
        "Team2": data.Team2,
        "Venue": data.Venue,
        "Toss_Winner": data.Toss_Winner,
        "Toss_Decision": data.Toss_Decision,
        "Season": data.Season
    }])

    # Convert features into strings
    for column in input_data.columns:

        input_data[column] = (
            input_data[column].astype(str)
        )

    # Get model probabilities
    probabilities = model.predict_proba(
        input_data
    )[0]

    classes = model.named_steps[
        "classifier"
    ].classes_

    # Get scores for both playing teams
    team1_score = 0.0
    team2_score = 0.0

    for team, probability in zip(
        classes,
        probabilities
    ):

        if team == data.Team1:
            team1_score = float(probability)

        elif team == data.Team2:
            team2_score = float(probability)

    # Calculate relative scores
    total_score = team1_score + team2_score

    if total_score == 0:

        raise HTTPException(
            status_code=400,
            detail="Model could not calculate scores for these teams."
        )

    team1_percentage = round(
        (team1_score / total_score) * 100,
        2
    )

    team2_percentage = round(
        (team2_score / total_score) * 100,
        2
    )

    # Select predicted winner
    if team1_score >= team2_score:

        predicted_winner = data.Team1

    else:

        predicted_winner = data.Team2

    # Return prediction
    return {
        "match": f"{data.Team1} vs {data.Team2}",

        "predicted_winner": predicted_winner,

        "team1": data.Team1,

        "team1_relative_score": team1_percentage,

        "team2": data.Team2,

        "team2_relative_score": team2_percentage,

        "note": "Relative model scores, not calibrated winning probabilities."
    }



# ==============================
# CRICKETIQ RAG CHAT API
# ==============================

class ChatRequest(BaseModel):
    question: str


def retrieve_rag_information(question, top_k=3):

    question_vector = rag_vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector,
        rag_vectors
    )[0]

    best_indices = scores.argsort()[::-1][:top_k]

    results = []

    for index in best_indices:

        if scores[index] <= 0:
            continue

        chunk = rag_chunks[index]

        results.append({
            "text": chunk.page_content,
            "source": chunk.metadata["source"],
            "score": float(scores[index])
        })

    return results


@app.post("/chat")
def chat_with_cricketiq(request: ChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    results = retrieve_rag_information(question)

    if not results:
        return {
            "answer": "Sorry, I could not find relevant information in the CricketIQ documents.",
            "sources": []
        }

    context = ""

    for result in results:
        context += (
            f"\nSource: {result['source']}\n"
            f"Information: {result['text']}\n"
        )

    prompt = f"""
You are CricketIQ, an assistant for PSL cricket analysis.

Answer using ONLY the provided context.

Rules:
1. Never invent facts or statistics.
2. If information is missing, say so.
3. If sources disagree, explain the disagreement.
4. Use simple and clear language.
5. Mention relevant source filenames.

CONTEXT:
{context}

USER QUESTION:
{question}
"""

    try:

        response = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        answer = response.choices[0].message.content

        return {
            "question": question,
            "answer": answer,
            "sources": [
                result["source"] for result in results
            ]
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Groq API error: {str(error)}"
        )
