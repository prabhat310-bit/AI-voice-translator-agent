#Tools for the agent

from langchain.tools import tool
from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv

load_dotenv()

llm = init_chat_model(
    "groq:llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


@tool
def detect_language(text: str) -> str:
    """Detect the language of the given text"""

    prompt = f"Detect the language of this text: {text}"

    response = llm.invoke(prompt)

    return response.content


@tool
def translate_text(text: str, target_language: str) -> str:
    """Translate text into the target language"""

    prompt = f"Translate this text to {target_language}: {text}"

    response = llm.invoke(prompt)

    return response.content