import os
import json
from pathlib import Path
from langchain_openai import ChatOpenAI

from planner_schema import ComparisonPlan
from planner_prompt import PLANNER_SYSTEM_PROMPT


def build_planner_input(user_text: str) -> str:
    planner_input = {
        "user_text": user_text
    }
    return json.dumps(planner_input, indent=2)


def _read_openai_key_from_env_file() -> str | None:
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.exists():
        return None

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith("OPENAI_API_KEY="):
            continue
        _, value = line.split("=", 1)
        cleaned_value = value.strip().strip('"').strip("'")
        return cleaned_value or None
    return None


def _resolve_openai_api_key() -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        return api_key

    api_key = _read_openai_key_from_env_file()
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
        return api_key

    raise RuntimeError(
        "OPENAI_API_KEY is missing. Add it to .env or export it in your terminal session."
    )


def create_planner():
    api_key = _resolve_openai_api_key()
    llm = ChatOpenAI(model="gpt-4.1-mini", api_key=api_key)
    structured_llm = llm.with_structured_output(ComparisonPlan)
    return structured_llm


def generate_comparison_plan(user_text: str) -> ComparisonPlan:
    planner = create_planner()
    planner_input = build_planner_input(user_text)

    result = planner.invoke([
        {"role": "system", "content": PLANNER_SYSTEM_PROMPT},
        {"role": "user", "content": planner_input}
    ])

    return result
