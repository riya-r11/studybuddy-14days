# Terminal (Windows: .venv\Scripts\activate)
#   python -m venv .venv
#   source .venv/bin/activate
#   pip install langchain langchain-groq python-dotenv
# .env file:  GROQ_API_KEY=your-key-here

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from studybuddy.llm import get_llm


llm = get_llm()

reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])
print(reply.content)
