from typing import Literal

from pydantic import BaseModel, Field


class MatchPredictionRequest(BaseModel):
    Team1: str
    Team2: str
    Venue: str
    Toss_Winner: str
    Toss_Decision: Literal["bat", "field"]
    Season: str


class ChatRequest(BaseModel):
    question: str = Field(max_length=1000)
