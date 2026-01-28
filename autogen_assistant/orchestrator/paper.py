from __future__ import annotations

from typing import Optional, Dict, Any

from autogen_assistant.config import load_llm_config
from autogen_assistant.agents.user import create_user_agent
from autogen_assistant.paper.planner import create_planner_agent
from autogen_assistant.paper.writer import create_paper_writer_agent
from autogen_assistant.utils.fallback import basic_write, compose_paper_from_outline


def plan_paper(
    task: str,
    final_report: str,
    style: Optional[str] = None,
    target_venue: Optional[str] = None,
    words: Optional[int] = None,
    llm_config_path: Optional[str] = None,
) -> Dict[str, Any]:
    llm_config = load_llm_config(llm_config_path)
    outline = ""
    if llm_config:
        user = create_user_agent(code_execution=False, llm_config=llm_config)
        planner = create_planner_agent(llm_config=llm_config)
        msg = (
            f"Topic: {task}\n\n"
            f"Final report summary:\n{final_report}\n\n"
            f"Style: {style or 'neutral'}; Target venue: {target_venue or 'unspecified'}; "
            f"Target length: {words or 'flexible'} words.\n"
            "Produce a detailed outline with section headings and 3–5 bullets per section. "
            "Suggest 2–3 figures/tables if applicable."
        )
        r = user.run(recipient=planner, message=msg, max_turns=6)
        r.process()
        outline = (r.summary or "").strip()
    if not outline:
        # Basic deterministic outline
        outline = (
            f"Title: {task}\n\n"
            "Abstract:\n- Problem statement\n- Approach and contribution\n- Key findings\n- Implications\n\n"
            "Introduction:\n- Context and motivation\n- Problem definition\n- Contributions\n- Paper structure\n\n"
            "Background/Related Work:\n- Prior approaches\n- Gaps\n- Positioning\n\n"
            "Methodology:\n- Data/assumptions\n- Method steps\n- Tools/frameworks\n\n"
            "Results:\n- Findings\n- Comparisons\n- Limitations\n\n"
            "Discussion:\n- Interpretation\n- Risks\n- Future work\n\n"
            "Conclusion:\n- Summary\n- Impact\n- Next steps\n\n"
            "References:\n- Add citations as available\n"
        )
    return {"outline": outline}


def write_paper(
    outline: str,
    style: Optional[str] = None,
    words: Optional[int] = None,
    llm_config_path: Optional[str] = None,
) -> Dict[str, Any]:
    llm_config = load_llm_config(llm_config_path)
    paper_text = ""
    if llm_config:
        user = create_user_agent(code_execution=False, llm_config=llm_config)
        writer = create_paper_writer_agent(llm_config=llm_config)
        msg = (
            f"Outline:\n{outline}\n\n"
            f"Style: {style or 'neutral'}; Target length: {words or 'flexible'} words.\n"
            "Write a coherent manuscript with the standard sections. Keep it beginner‑friendly."
        )
        r = user.run(recipient=writer, message=msg, max_turns=8)
        r.process()
        paper_text = (r.summary or "").strip()
    if not paper_text:
        paper_text = compose_paper_from_outline(outline, style=style, words=words)
    return {"paper": paper_text}
