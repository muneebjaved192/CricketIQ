
from pathlib import Path
import os
import pickle

from dotenv import load_dotenv
from groq import Groq
from sklearn.metrics.pairwise import cosine_similarity

# Project paths
RAG_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = RAG_DIR.parent
DB_PATH = RAG_DIR / "vector_store" / "cricketiq_tfidf.pkl"

# Load Groq API key
load_dotenv(PROJECT_ROOT / ".env")
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found!")

client = Groq(api_key=api_key)

# Load TF-IDF knowledge base
with open(DB_PATH, "rb") as file:
    knowledge_base = pickle.load(file)

chunks = knowledge_base["chunks"]
vectorizer = knowledge_base["vectorizer"]
vectors = knowledge_base["vectors"]


def retrieve_information(question, top_k=3):

    question_vector = vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector, vectors
    )[0]

    best_indices = scores.argsort()[::-1][:top_k]

    results = []

    for index in best_indices:

        if scores[index] <= 0:
            continue

        chunk = chunks[index]

        results.append({
            "text": chunk.page_content,
            "source": chunk.metadata["source"],
            "score": float(scores[index])
        })

    return results


def ask_cricketiq(question):

    results = retrieve_information(question)

    if not results:
        return "Sorry, I could not find relevant information in the CricketIQ documents."

    context = ""

    for result in results:
        context += (
            f"\nSource: {result['source']}\n"
            f"Information: {result['text']}\n"
        )

    prompt = f"""
You are CricketIQ, an assistant for PSL cricket analysis.

Answer the user's question using ONLY the information
provided in the context below.

Rules:
1. Do not invent statistics or facts.
2. If information is missing, clearly say so.
3. If sources disagree, explain the disagreement.
4. Keep answers simple and clear.
5. Mention the source filename in your answer.

CONTEXT:
{context}

USER QUESTION:
{question}
"""

    response = client.chat.completions.create(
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

    return answer


# Interactive chatbot
print("\n================================")
print("       CRICKETIQ RAG CHATBOT")
print("================================")
print("Ask questions about PSL project documents.")
print("Type 'exit' to stop.\n")

while True:

    question = input("You: ").strip()

    if question.lower() in ["exit", "quit"]:
        print("CricketIQ: Goodbye!")
        break

    if not question:
        continue

    try:
        answer = ask_cricketiq(question)

        print("\nCricketIQ:", answer)
        print("\n" + "=" * 60 + "\n")

    except Exception as error:
        print("\nError:", error)
