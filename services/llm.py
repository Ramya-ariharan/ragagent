# services/llm.py

from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()





api_key = os.getenv("GROQ_API_KEY")
print(api_key)

def get_llm():

    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        api_key=api_key
    )