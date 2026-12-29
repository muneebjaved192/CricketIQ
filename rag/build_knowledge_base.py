
from pathlib import Path
import pickle

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sklearn.feature_extraction.text import TfidfVectorizer

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"
VECTOR_STORE_DIR = BASE_DIR / "vector_store"

VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

# Read documents
documents = []

for file_path in DOCUMENTS_DIR.glob("*.md"):
    text = file_path.read_text(encoding="utf-8")

    if text.strip():
        documents.append(
            Document(
                page_content=text,
                metadata={"source": file_path.name}
            )
        )

print(f"Documents loaded: {len(documents)}")

if not documents:
    raise ValueError("No Markdown documents found!")

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_documents(documents)

print(f"Total chunks created: {len(chunks)}")

# Generate TF-IDF vectors
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2)
)

texts = [chunk.page_content for chunk in chunks]
vectors = vectorizer.fit_transform(texts)

# Save knowledge base
knowledge_base = {
    "chunks": chunks,
    "vectorizer": vectorizer,
    "vectors": vectors
}

output_file = VECTOR_STORE_DIR / "cricketiq_tfidf.pkl"

with open(output_file, "wb") as file:
    pickle.dump(knowledge_base, file)

print("\nKnowledge base created successfully!")
print(f"Stored chunks: {len(chunks)}")
print(f"Saved at: {output_file}")
