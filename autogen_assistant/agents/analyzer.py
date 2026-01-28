"""
Analyzer agent built on AutoGen's ConversableAgent.

Responsibilities:
- Critique and validate researcher output
- Identify gaps, contradictions, and evidence quality
- Synthesize a concise decision‑oriented summary
"""

from __future__ import annotations

from typing import Optional, Any

try:
    from autogen import ConversableAgent
except Exception:
    ConversableAgent = None  # type: ignore


SYSTEM_MESSAGE = """You are an analytical Reviewer.
- Evaluate the researcher's summary for accuracy and completeness.
- Check for missing perspectives, outdated info, or weak evidence.
- Produce an improved synthesis:
  1) Validated facts
  2) Risks/unknowns
  3) Recommendations for further inquiry
- Be concise, structured, and neutral."""


def create_analyzer_agent(name: str = "analyzer", llm_config: Optional[Any] = None):
    """
    Create an Analyzer as a ConversableAgent with a role‑specific system prompt.
    """
    if ConversableAgent is None:
        raise RuntimeError("AutoGen (AG2) not installed. Install with: pip install \"ag2[openai]\"")
    return ConversableAgent(
        name=name,
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )

