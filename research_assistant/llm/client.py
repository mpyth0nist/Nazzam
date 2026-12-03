from ollama import chat
from openai import OpenAI
from labs.Nazzam.research_assistant.config import MODEL
import os


client = OpenAI(
    api_key = os.environ.get('GROQ_KEY')
)

def llm(messages, tools: list | None, model: str = MODEL) -> str:
    response = client(
        model=model,
        messages=messages,
        tools=tools
    )
    return response.choices[0].message.content
