from jinja2 import Template
from pathlib import Path
from ..llm.client import llm

def evaluate_paper(data: list[dict]):

    system_prompt = Path('../../prompts/reflection_prompt.md').read_text(encoding='utf-8')
    user_message = f"""Evaluate the following research draft against the user query and retrieved sources.

    <user_query>
    {data['user_query']}
    </user_query>

    <retrieved_sources>
    {data['sources']}
    </retrieved_sources>

    <research_draft>
    {data['draft_content']}
    </research_draft>"""


    messages = [
        {'role' : 'system', 'content' : system_prompt},
        {'role' : 'user', 'content': user_message}
    ]

    result = llm(messages)

    