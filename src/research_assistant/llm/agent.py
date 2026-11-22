from ..tools.search import search_web, extract_pages
from pathlib import Path
from .client import llm


def run_agent(query: str):

    MAX_ITERATIONS = 5

    AVAILABLE_TOOLS = {
        'search_web' : search_web,
        'extract_pages' : extract_pages
    }
    TOOLS = [search_web, extract_pages]


    system_prompt = Path('../../prompts/research_draft_prompt.md').read_text(encoding='utf-8')
    messages = [
        {'role' : 'system', 'content': system_prompt},
        {'role' : 'user', 'content': query}
    ]

    for _ in range(MAX_ITERATIONS):

        message = llm(messages, TOOLS)

        print('messages being sent : ', message)
        messages.append(message)

        tool_calls = message.tool_calls or []

        if not tool_calls:
            return message.content or ""

        for call in tool_calls:
            name = call.function.name
            arguments = call.function.arguments

            tool = AVAILABLE_TOOLS.get(name)

            if not tool:
                return 'Unknown Tool.'

            result = tool(**arguments)

            print(str(result))

            messages.append(
                {
                    'role':'tool',
                    'tool_name': name,
                    'content': str(result)
                }
            )
    return 'Reached maximum number of iterations'


    
