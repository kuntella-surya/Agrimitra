from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# =========================
# LOAD EMBEDDING MODEL
# =========================
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# =========================
# LOAD CHROMADB
# =========================
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")

vector_db = Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=embedding_model
)


print("Collection Count:", vector_db._collection.count())


retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

# =========================
# RETRIEVE FUNCTION
# =========================
def retrieve_documents(question):
    print("=" * 60)
    print("QUESTION:", question)

    docs = retriever.invoke(question)

    print("Retrieved Docs:", len(docs))

    for i, doc in enumerate(docs):
        print(f"\nDocument {i+1}")
        print(doc.page_content[:300])

    print("=" * 60)

    return docs
if __name__ == "__main__":
    retrieve_documents("How to increase soil fertility?")