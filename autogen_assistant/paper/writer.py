from __future__ import annotations

from typing import Optional, Any

try:
    from autogen import ConversableAgent
except Exception:
    ConversableAgent = None  # type: ignore


SYSTEM_MESSAGE = (
    "You are an academic writer. Produce a coherent research manuscript from an outline. "
    "Write in an objective tone. Follow the requested style when specified (APA/IEEE). "
    "Include sections: Title, Abstract, Introduction, Background, Methodology, Results, "
    "Discussion, Conclusion, References. Keep paragraphs concise and logically connected."
)


def create_paper_writer_agent(name: str = "paper_writer", llm_config: Optional[Any] = None):
    if ConversableAgent is None:
        raise RuntimeError("AutoGen (AG2) not installed. Install with: pip install \"ag2[openai]\"")
    return ConversableAgent(
        name=name,
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )

