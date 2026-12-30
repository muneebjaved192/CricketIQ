import pickle
from functools import lru_cache
from pathlib import Path

from sklearn.metrics.pairwise import cosine_similarity

DB_PATH = Path(__file__).resolve().parent / "vector_store" / "cricketiq_tfidf.pkl"

MODEL_NAME = "openai/gpt-oss-120b"

NO_RESULTS_ANSWER = "Sorry, I could not find relevant information in the CricketIQ documents."


@lru_cache
def load_knowledge_base():
    with open(DB_PATH, "rb") as file:
        return pickle.load(file)


def retrieve(question, top_k=3):
    knowledge_base = load_knowledge_base()
    question_vector = knowledge_base["vectorizer"].transform([question])
    scores = cosine_similarity(question_vector, knowledge_base["vectors"])[0]
    results = []

    for index in scores.argsort()[::-1][:top_k]:
        if scores[index] <= 0:
            continue

        chunk = knowledge_base["chunks"][index]

        results.append({
            "text": chunk.page_content,
            "source": chunk.metadata["source"],
            "score": float(scores[index])
        })

    return results


def build_prompt(question, results):
    context = "".join(
        f"\nSource: {result['source']}\nInformation: {result['text']}\n"
        for result in results
    )

    return f"""
You are CricketIQ, an assistant for PSL cricket analysis.

Answer using ONLY the provided context.

Rules:
1. Never invent facts or statistics.
2. If information is missing, say so.
3. If sources disagree, explain the disagreement.
4. Use simple and clear language.
5. Mention relevant source filenames.
6. Reply in plain text without Markdown formatting or tables.

CONTEXT:
{context}

USER QUESTION:
{question}
"""


def generate_answer(client, question, results):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": build_prompt(question, results)}],
        temperature=0.2
    )

    return response.choices[0].message.content or "Sorry, I could not generate an answer. Please try again."
