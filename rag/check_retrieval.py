
from pathlib import Path
import pickle

from sklearn.metrics.pairwise import cosine_similarity

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "vector_store" / "cricketiq_tfidf.pkl"

# Load saved knowledge base
with open(DB_PATH, "rb") as file:
    knowledge_base = pickle.load(file)

chunks = knowledge_base["chunks"]
vectorizer = knowledge_base["vectorizer"]
vectors = knowledge_base["vectors"]

# User question
question = "Which team has the most wins in PSL?"

# Convert question into TF-IDF vector
question_vector = vectorizer.transform([question])

# Calculate cosine similarity
scores = cosine_similarity(question_vector, vectors)[0]

# Retrieve top 2 relevant chunks
best_indices = scores.argsort()[::-1][:2]

print("\n===== CRICKETIQ RAG SEARCH =====")
print("Question:", question)

# Check whether relevant information exists
if len(best_indices) == 0 or scores[best_indices[0]] == 0:
    print("\nNo relevant information found.")

else:
    print("\n===== TOP 2 RELEVANT RESULTS =====")

    for rank, index in enumerate(best_indices, start=1):

        chunk = chunks[index]
        similarity = float(scores[index])

        print(f"\nResult {rank}")
        print("Source:", chunk.metadata["source"])
        print("Similarity Score:", round(similarity, 4))

        print("\nRelevant Information:")
        print(chunk.page_content)

        print("\n" + "=" * 60)

print("\nRAG retrieval test completed!")
