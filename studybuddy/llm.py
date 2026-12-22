
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env

def get_llm():
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3
    )
    return llm

# only creates and returns the model. It doesn't ask a question or print a response.