from django.test import TestCase

# Create your tests here.
# services/retriever.py
import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "./chroma_db")

def get_retriever(k=3):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    
    vector_store = Chroma(
        persist_directory=CHROMA_DB_DIR,
        embedding_function=embeddings,
        collection_name="support_docs"
    )
    
    return vector_store.as_retriever(search_kwargs={"k": k})