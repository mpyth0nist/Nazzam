from ollama import chat

from research_assistant.config import MODEL


def llm(messages, tools: list, model: str = MODEL) -> str:
    response = chat(
        model=model,
        messages=messages,
        tools=tools
    )
    return response.message
