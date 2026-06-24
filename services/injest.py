from services.pdf_load import load_all_pdfs
from services.chunker import split_pdf_text

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

CHROMA_DB_DIR = "./chroma_db"


def ingest_documents():

    print("📄 Loading PDFs...")
    docs = load_all_pdfs()

    print("✂️ Creating chunks...")

    all_chunks = []

    for doc in docs:

        chunks = split_pdf_text(doc["content"])

        for chunk in chunks:

            all_chunks.append({
                "text": chunk,
                "source": doc["source"]
            })

    print(f"✅ Total Chunks: {len(all_chunks)}")

    print("🔢 Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("💾 Storing in ChromaDB...")

    vector_store = Chroma.from_texts(
        texts=[c["text"] for c in all_chunks],
        embedding=embeddings,
        persist_directory=CHROMA_DB_DIR,
        collection_name="support_docs",
        metadatas=[
            {"source": c["source"]}
            for c in all_chunks
        ]
    )

    print("✅ Ingestion Completed")

    return vector_store