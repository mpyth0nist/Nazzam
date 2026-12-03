from tavily import TavilyClient

from research_assistant.config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)

def search_web(query: str) -> list[dict]:

    response = client.search(
        query=query,
        search_depth="basic",
        max_results=6,
        topic="general"
    )

    return response["results"]

def extract_pages(urls: list[str]) -> list[dict]:
    response = client.extract(urls=urls)
    
    return response["results"]








