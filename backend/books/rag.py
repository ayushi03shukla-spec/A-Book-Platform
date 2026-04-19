from sentence_transformers import SentenceTransformer
import chromadb
from .models import Book


# 🔹 Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')


# 🔹 FIX: Use PersistentClient (THIS is the key)
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"   # ✅ simple + reliable
)

collection = chroma_client.get_or_create_collection(name="books")


# 🔹 Store books in vector DB
def store_books():
    books = Book.objects.all()

    for book in books:
        description = book.description or "No description available"

        collection.upsert(
            documents=[description],
            metadatas=[{"title": book.title}],
            ids=[str(book.id)]
        )

    print("✅ Books stored in vector DB")


# 🔹 Query similar books
def query_books(question):
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    documents = results.get("documents", [])

    if documents and len(documents) > 0:
        return documents[0]

    return []


# 🔹 Generate answer (FREE version)
def generate_answer(question):
    context_docs = query_books(question)

    if not context_docs:
        return "No relevant books found."

    answer = "Based on your interest, you might like:\n\n"

    for i, doc in enumerate(context_docs, 1):
        answer += f"{i}. {doc[:100]}...\n"

    return answer