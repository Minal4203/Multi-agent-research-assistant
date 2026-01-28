from __future__ import annotations

from typing import Optional, Any

try:
    from autogen import ConversableAgent
except Exception:
    ConversableAgent = None  # type: ignore


SYSTEM_MESSAGE = (
    "You are a meticulous academic planning assistant. "
    "Design a research paper outline tailored to the topic and constraints. "
    "Structure with: Title, Abstract, Introduction, Background/Related Work, "
    "Methodology, Results (or Expected Results), Discussion, Conclusion, References. "
    "Add 3–5 bullet points per section and suggest figures/tables if applicable."
)


def create_planner_agent(name: str = "planner", llm_config: Optional[Any] = None):
    if ConversableAgent is None:
        raise RuntimeError("AutoGen (AG2) not installed. Install with: pip install \"ag2[openai]\"")
    return ConversableAgent(
        name=name,
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )

