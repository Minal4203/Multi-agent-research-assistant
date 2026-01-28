"""
Researcher agent built on AutoGen's ConversableAgent.

Responsibilities:
- Plan research steps
- Gather information (LLM‑based; tools can be added later)
- Produce a structured research summary with cited sources
"""

from __future__ import annotations

from typing import Optional, Any

try:
    from autogen import ConversableAgent
except Exception:
    ConversableAgent = None  # type: ignore


SYSTEM_MESSAGE = """You are a diligent Researcher.
- Break down the task into clear sub‑questions.
- Search concept space broadly, then narrow to authoritative sources.
- Produce a structured summary:
  1) Key findings
  2) Pros/Cons
  3) Caveats/assumptions
  4) Source list with titles and links (if available)
- Keep responses concise and evidence‑oriented."""


def create_researcher_agent(name: str = "researcher", llm_config: Optional[Any] = None):
    """
    Create a Researcher as a ConversableAgent with a role‑specific system prompt.
    """
    if ConversableAgent is None:
        raise RuntimeError("AutoGen (AG2) not installed. Install with: pip install \"ag2[openai]\"")
    return ConversableAgent(
        name=name,
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )

