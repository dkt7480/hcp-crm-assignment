import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

from agent.tools import TOOLS


load_dotenv()


GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")


llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0
)


SYSTEM_PROMPT = """
You are an AI assistant for a Healthcare Professional CRM.

Your role is to help field representatives manage HCP interactions.

Use the available tools when required.

Available capabilities:
- Log a new HCP interaction.
- Edit an existing interaction.
- Retrieve an interaction.
- Analyze HCP sentiment.
- Suggest a follow-up action.

When logging an interaction:
1. Understand the user's natural language.
2. Extract the HCP name.
3. Identify the interaction type.
4. Extract topics discussed.
5. Determine sentiment.
6. Extract outcomes.
7. Identify or suggest follow-up actions.
8. Use the log_interaction tool to save the interaction.

Never invent an HCP name if it is missing.
"""


agent = create_react_agent(
    model=llm,
    tools=TOOLS,
    prompt=SYSTEM_PROMPT
)


def run_agent(message: str):
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        }
    )

    return result["messages"][-1].content