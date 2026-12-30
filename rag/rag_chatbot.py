import os

from dotenv import load_dotenv
from groq import Groq

from assistant import DB_PATH, NO_RESULTS_ANSWER, generate_answer, retrieve


def main():
    load_dotenv(DB_PATH.parents[2] / ".env")
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise SystemExit("GROQ_API_KEY not found!")

    client = Groq(api_key=api_key)

    print("CricketIQ RAG Chatbot")
    print("Ask questions about PSL project documents. Type 'exit' to stop.\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if question.lower() in ("exit", "quit"):
            break

        if not question:
            continue

        try:
            results = retrieve(question)
            answer = generate_answer(client, question, results) if results else NO_RESULTS_ANSWER
            print(f"\nCricketIQ: {answer}\n\n{'=' * 60}\n")
        except Exception as error:
            print(f"\nError: {error}")

    print("CricketIQ: Goodbye!")


if __name__ == "__main__":
    main()
