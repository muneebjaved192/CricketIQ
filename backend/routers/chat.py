from fastapi import APIRouter

from backend.schemas import ChatRequest
from backend.services.chat import answer_question

router = APIRouter(tags=["Chat"])


@router.post("/chat")
def chat_with_cricketiq(request: ChatRequest):
    return answer_question(request.question)
