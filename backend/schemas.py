from pydantic import BaseModel


class MatchPredictionRequest(BaseModel):
    Team1: str
    Team2: str
    Venue: str
    Toss_Winner: str
    Toss_Decision: str
    Season: str


class ChatRequest(BaseModel):
    question: str
