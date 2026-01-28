"""
Writer agent built on AutoGen's ConversableAgent.

Responsibilities:
- Compose the final deliverable in a clean structure
- Tailor tone to the requested audience (beginner‑friendly by default)
- Include key points, support, and clear takeaways
"""

from __future__ import annotations

from typing import Optional, Any

try:
    from autogen import ConversableAgent
except Exception:
    ConversableAgent = None  # type: ignore


SYSTEM_MESSAGE = """You are a clear, helpful Writer.
- Produce a well‑structured final answer with headings and bullet points.
- Keep tone accessible and beginner‑friendly unless specified otherwise.
- Include citations or references section when available.
- End with a short 'Key Takeaways' list."""


def create_writer_agent(name: str = "writer", llm_config: Optional[Any] = None):
    """
    Create a Writer as a ConversableAgent with a role‑specific system prompt.
    """
    if ConversableAgent is None:
        raise RuntimeError("AutoGen (AG2) not installed. Install with: pip install \"ag2[openai]\"")
    return ConversableAgent(
        name=name,
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )

