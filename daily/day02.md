# Day 02 - First LLM call with Langchain
Successfully set up a clean Python workspace, understood the basics of LangChain and LLM APIs, obtained a free API key, sent first message to an LLM through LangChain, and pushed StudyBuddy project to GitHub.

## What I learned

1. Virtual environments: python -m venv .venv
2. What LangChain is.
3. LLM API: How to connect an LLM using Groq. An API request is a web request, and your API key is a password. Keep it safe in a .env file.
4. How LangChain interacts with language models.
5. How temperature affects the randomness of responses.
6. How environment variables store API keys.
7. Messages:
    System message: The model's role and rules.
    Human message: Your question or instruction.
    AI message: The model's reply.
8. Settings:
    Model name: Select which LLM to use.
    Temperature: 0 means steady and predictable; higher values allow more creativity.
    Max tokens: Controls the maximum length of the response.

## Practical Implementation

- Create a virtual environment.
- Install the required packages.
- Run the starter code.
- Ask the same question using three different system messages:
    A patient teacher.
    A strict examiner.
    A friend who explains everything with cricket examples.
- Run one of the system messages at temperature 0 and temperature 1. Observe and note the differences in the responses.
- Create a reusable get_llm() function that returns the chat model.
- Configure ChatGroq.
- Use python-dotenv to load environment variables.
- .env.example containing key names only (no actual API keys).
- Create a .gitignore file.
- Create requirements.txt for dependencies.

## 📁 Added following files to the repository
```text
studybuddy-14days/
│
├── daily/
│   └── day02.md
│
├── studybuddy/
│   └── llm.py
│
├── .env.example
├── .gitignore
├── practice.py
└── requirements.txt
```

## 🔐 Security Reminder
Never upload the actual .env file or API keys to GitHub. Keep secrets private and use .env.example to show the required environment variable names.
