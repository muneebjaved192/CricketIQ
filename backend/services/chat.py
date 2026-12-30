import logging

from fastapi import HTTPException
from groq import Groq

from backend.config import GROQ_API_KEY
from rag.assistant import NO_RESULTS_ANSWER, generate_answer, load_knowledge_base, retrieve

logger = logging.getLogger(__name__)

groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

if groq_client is None:
    logger.warning("GROQ_API_KEY is not set; the chat assistant is disabled.")

try:
    load_knowledge_base()
except Exception:
    logger.exception("Could not load the knowledge base")


def answer_question(question):
    question = question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        results = retrieve(question)
    except Exception as error:
        logger.exception("Retrieval failed")
        raise HTTPException(status_code=500, detail="Knowledge base is unavailable.") from error

    if not results:
        return {"answer": NO_RESULTS_ANSWER, "sources": []}

    if groq_client is None:
        raise HTTPException(status_code=503, detail="Chat assistant is not configured. Set GROQ_API_KEY.")

    try:
        answer = generate_answer(groq_client, question, results)
    except Exception as error:
        logger.exception("Groq request failed")
        raise HTTPException(status_code=502, detail="The AI service is unavailable. Please try again.") from error

    return {
        "question": question,
        "answer": answer,
        "sources": [result["source"] for result in results]
    }
