# AI TRANSLATOR AGENT

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from tools import detect_language, translate_text
from dotenv import load_dotenv
import os

load_dotenv()


def build_agent():

    llm = init_chat_model(
        "groq:llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY")
    )

    tools = [
        detect_language,
        translate_text
    ]


    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""
You are an AI translation assistant.

Your job is to:
1. Detect the language of the user text.
2. Translate it into the target language.

Always use the tools provided to perform language detection and translation.
"""
    )

    return agent