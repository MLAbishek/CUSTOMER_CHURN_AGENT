import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(temp=0.6):
    if(os.getenv("GROQ_API_KEY") is None):
        raise ValueError("GROQ_API_KEY not found in environment variables")
    return ChatGroq(
        model_name="openai/gpt-oss-120b",
        temperature=temp,

        max_tokens=2000,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
