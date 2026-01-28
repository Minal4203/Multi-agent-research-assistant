"""
Sequential orchestration of User → Researcher → Analyzer → Writer.

This pipeline coordinates pairwise conversations between agents
and passes concise summaries forward between stages.
"""

from __future__ import annotations

from typing import Optional, Dict, Any

from autogen_assistant.config import load_llm_config
from autogen_assistant.agents.user import create_user_agent
from autogen_assistant.agents.researcher import create_researcher_agent
from autogen_assistant.agents.analyzer import create_analyzer_agent
from autogen_assistant.agents.writer import create_writer_agent
from autogen_assistant.tools.web_search import web_search
from autogen_assistant.utils.fallback import basic_research, basic_analysis, basic_write


def run_pipeline(
    task: str,
    llm_config_path: Optional[str] = None,
    max_turns_per_stage: int = 6,
    enable_code_execution: bool = False,
) -> Dict[str, Any]:
    """
    Run the four‑agent pipeline and return stage outputs.

    Returns:
      {
        "research_summary": str,
        "analysis_summary": str,
        "final_report": str,
      }
    """
    llm_config = load_llm_config(llm_config_path)

    user = None
    researcher = None
    analyzer = None
    writer = None
    if llm_config:
        user = create_user_agent(
            name="user",
            code_execution=enable_code_execution,
            work_dir="workspace",
            use_docker=False,
            llm_config=llm_config,
        )
        researcher = create_researcher_agent(llm_config=llm_config)
        analyzer = create_analyzer_agent(llm_config=llm_config)
        writer = create_writer_agent(llm_config=llm_config)

    # Register tools (if AG2 supports register_function in this environment)
    if llm_config:
        try:
            from autogen import register_function  # type: ignore
        except Exception:
            register_function = None  # type: ignore
        if register_function is not None and researcher is not None and user is not None:
            register_function(
                web_search,
                caller=researcher,
                executor=user,
                name="web_search",
                description="Search the web via DuckDuckGo Instant Answer and return top results.",
            )

    # Stage 1: User ↔ Researcher (LLM) or fallback
    research_summary = ""
    if llm_config and user is not None and researcher is not None:
        r1 = user.run(
            recipient=researcher,
            message=(
                f"Task: {task}\n\n"
                "Research the topic. Use the web_search tool when helpful to gather evidence. "
                "Provide a structured summary with sources."
            ),
            max_turns=max_turns_per_stage,
        )
        r1.process()
        research_summary = (r1.summary or "").strip()
    if not research_summary:
        research_summary = basic_research(task)

    # Stage 2: Analyzer ↔ Researcher (LLM) or fallback
    analysis_summary = ""
    if llm_config and analyzer is not None and researcher is not None:
        r2 = analyzer.run(
            recipient=researcher,
            message=(
                "Critique and refine the following research summary. "
                "Produce an improved synthesis with validated facts, risks, and recommendations.\n\n"
                f"{research_summary}"
            ),
            max_turns=max_turns_per_stage,
        )
        r2.process()
        analysis_summary = (r2.summary or "").strip()
    if not analysis_summary:
        analysis_summary = basic_analysis(research_summary)

    # Stage 3: Writer ↔ Analyzer (LLM) or fallback
    final_report = ""
    if llm_config and writer is not None and analyzer is not None:
        r3 = writer.run(
            recipient=analyzer,
            message=(
                "Compose the final answer in a clean structure (headings, bullets, citations). "
                "Keep it beginner‑friendly. End with key takeaways.\n\n"
                "Use this refined analysis:\n\n"
                f"{analysis_summary}"
            ),
            max_turns=max_turns_per_stage,
        )
        r3.process()
        final_report = (r3.summary or "").strip()
    if not final_report:
        final_report = basic_write(analysis_summary, research_summary)

    return {
        "research_summary": research_summary,
        "analysis_summary": analysis_summary,
        "final_report": final_report,
    }
