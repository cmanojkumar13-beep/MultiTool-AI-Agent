import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from tools import (
    calculator,
    get_current_datetime,
    analyze_text
)

load_dotenv()

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

# Register all available tools
tools = [
    calculator,
    get_current_datetime,
    analyze_text
]

# Create the AI Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a helpful AI assistant.

    You have access to these tools:
    1. Calculator
    2. Current Date and Time
    3. Text Analysis

    Instructions:
    - Use the calculator for mathematical calculations.
    - Use the date tool when users ask for current date or time.
    - Use the text analysis tool when users ask to count words or characters.
    - Always explain tool results clearly.
    - Never invent tool results.
    """
)

# Conversation memory
chat_history = []

def ask_agent(question):
    chat_history.append({"role": "user", "content": question})

    response = agent.invoke({"messages": chat_history})

    answer = response["messages"][-1].content
    chat_history.append({"role": "assistant", "content": answer})

    return answer