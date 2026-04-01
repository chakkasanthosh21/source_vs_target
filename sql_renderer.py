import json
from langchain_openai import ChatOpenAI

from sql_renderer_schema import SQLRenderResult
from sql_renderer_prompt import SQL_RENDERER_SYSTEM_PROMPT



def build_sql_renderer_input(plan: dict) -> str:
    return json.dumps(plan, indent=2)


def create_sql_renderer():
    llm = ChatOpenAI(model="gpt-4.1-mini")
    structured_llm = llm.with_structured_output(SQLRenderResult)
    return structured_llm


def generate_sql_from_plan(plan: dict) -> SQLRenderResult:
    renderer = create_sql_renderer()
    renderer_input = build_sql_renderer_input(plan)

    result = renderer.invoke([
        {"role": "system", "content": SQL_RENDERER_SYSTEM_PROMPT},
        {"role": "user", "content": renderer_input}
    ])

    return result