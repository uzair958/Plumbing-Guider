"""
Wrapper for Groq LLaMA API
"""

from langchain_groq import ChatGroq
from src.config import GROQ_API_KEY

def get_groq_llm(model_name: str = "llama-3.1-8b-instant"):
    return ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model=model_name,
        temperature=0.3
    )
