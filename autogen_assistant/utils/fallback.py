"""
Fallback content generators when LLM configuration is missing.

Produces non‑empty, beginner‑friendly outputs using a lightweight web search.
"""

from __future__ import annotations

from typing import Tuple, Optional

from autogen_assistant.tools.web_search import web_search
from autogen_assistant.data.basics import FRAMEWORKS


def basic_research(task: str, max_results: int = 5) -> str:
    """
    Produce a structured research summary using the built‑in web_search tool.
    """
    search_text = web_search(task, max_results=max_results)
    use_offline = ("No related topics found." in search_text) or (not search_text.strip())
    lines = []
    lines.append("Research Summary")
    lines.append("")
    lines.append("Task")
    lines.append(f"- {task}")
    lines.append("")
    if not use_offline:
        lines.append("Key Findings (from quick web search)")
        for line in search_text.splitlines():
            if line.startswith("Query:"):
                continue
            if line.strip():
                lines.append(f"- {line.strip()}")
    else:
        lines.append("Key Findings (offline baseline)")
        lines.append("- Overview of common LLM agent frameworks and their trade‑offs:")
        for name, info in FRAMEWORKS.items():
            lines.append(f"- {name}: {info['overview']}")
            lines.append(f"  Pros: {', '.join(info['pros'])}")
            lines.append(f"  Cons: {', '.join(info['cons'])}")
            lines.append(f"  Use cases: {', '.join(info['use_cases'])}")
    lines.append("")
    lines.append("Notes")
    lines.append("- This is a lightweight summary. For deeper evidence, enable LLMs via OAI_CONFIG_LIST.")
    return "\n".join(lines)


def basic_analysis(research_text: str) -> str:
    """
    Produce a simple analysis highlighting recommendations and caveats.
    """
    lines = []
    lines.append("Analysis Summary")
    lines.append("")
    lines.append("Validated Facts")
    lines.append("- Sources and findings were gathered via a quick web search.")
    lines.append("- Evidence quality varies; consider verifying with authoritative documentation.")
    lines.append("")
    lines.append("Risks / Unknowns")
    lines.append("- Web search may return outdated or shallow information.")
    lines.append("- Missing quantitative benchmarks without deeper review.")
    lines.append("")
    lines.append("Recommendations")
    lines.append("- Cross‑check top sources; read recent docs and release notes.")
    lines.append("- Prioritize frameworks with active community and stable APIs.")
    lines.append("- If needed, re‑run with LLMs enabled for richer synthesis and citations.")
    return "\n".join(lines)


def basic_write(analysis_text: str, research_text: str) -> str:
    """
    Compose a clean final report using the research and analysis texts.
    """
    lines = []
    lines.append("Final Report")
    lines.append("")
    lines.append("Overview")
    lines.append("- This report summarizes quick findings and a basic analysis on the requested topic.")
    lines.append("")
    lines.append("Research (Condensed)")
    for line in research_text.splitlines():
        if line.strip():
            lines.append(f"- {line.strip()}")
    lines.append("")
    lines.append("Analysis (Condensed)")
    for line in analysis_text.splitlines():
        if line.strip():
            lines.append(f"- {line.strip()}")
    lines.append("")
    lines.append("Key Takeaways")
    lines.append("- Use authoritative sources and recent docs for decisions.")
    lines.append("- Evaluate community health, feature sets, and costs.")
    lines.append("- Enable LLMs to improve synthesis quality and citations.")
    return "\n".join(lines)


def compose_paper_from_outline(outline: str, style: Optional[str] = None, words: Optional[int] = None) -> str:
    s = {}
    title = ""
    current = None
    for raw in outline.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.lower().startswith("title:"):
            title = line.split(":", 1)[1].strip()
            current = None
            continue
        keys = [
            "Abstract",
            "Introduction",
            "Background/Related Work",
            "Methodology",
            "Results",
            "Discussion",
            "Conclusion",
            "References",
        ]
        matched = None
        for k in keys:
            if line.lower().startswith(k.lower()):
                matched = k
                break
        if matched is not None:
            current = matched
            if current not in s:
                s[current] = []
            continue
        if line.startswith("-"):
            if current is None:
                current = "Introduction"
                if current not in s:
                    s[current] = []
            s[current].append(line.lstrip("- ").strip())

    def bullets_to_paragraph(bullets):
        if not bullets:
            return ""
        return " ".join(b.strip() for b in bullets)

    sty = (style or "").strip().upper()
    lines = []
    if sty == "IEEE":
        if title:
            lines.append(f"{title}")
        lines.append("")
        lines.append("Abstract")
        lines.append(bullets_to_paragraph(s.get("Abstract", [])))
        lines.append("")
        lines.append("Index Terms - LLM agents; orchestration; AutoGen; LangChain; LangGraph; CrewAI")
        lines.append("")
        lines.append("I. Introduction")
        intro = bullets_to_paragraph(s.get("Introduction", []))
        lines.append(intro + (" See [1]." if intro else ""))
        lines.append("")
        lines.append("II. Background and Related Work")
        bg = bullets_to_paragraph(s.get("Background/Related Work", []))
        lines.append(bg + (" See [2], [3]." if bg else ""))
        lines.append("")
        lines.append("III. Methodology")
        meth = bullets_to_paragraph(s.get("Methodology", []))
        lines.append(meth + (" Cf. [4]." if meth else ""))
        lines.append("")
        lines.append("IV. Results")
        res = bullets_to_paragraph(s.get("Results", []))
        lines.append(res)
        lines.append("")
        lines.append("V. Discussion")
        lines.append(bullets_to_paragraph(s.get("Discussion", [])))
        lines.append("")
        lines.append("VI. Conclusion")
        lines.append(bullets_to_paragraph(s.get("Conclusion", [])))
        lines.append("")
        lines.append("References")
        refs = s.get("References", [])
        if not refs:
            refs = [
                "[1] AutoGen/AG2 Documentation",
                "[2] LangChain Documentation",
                "[3] LangGraph Documentation",
                "[4] CrewAI Documentation",
            ]
        for r in refs:
            lines.append(r)
        return "\n".join(lines)

    if sty == "APA":
        if title:
            lines.append(f"{title}")
        lines.append("")
        lines.append("Abstract")
        lines.append(bullets_to_paragraph(s.get("Abstract", [])))
        lines.append("")
        lines.append("Keywords: LLM agents; orchestration; AutoGen; LangChain; LangGraph; CrewAI")
        lines.append("")
        lines.append("Introduction")
        lines.append(bullets_to_paragraph(s.get("Introduction", [])))
        lines.append("")
        lines.append("Background")
        lines.append(bullets_to_paragraph(s.get("Background/Related Work", [])))
        lines.append("")
        lines.append("Method")
        lines.append(bullets_to_paragraph(s.get("Methodology", [])))
        lines.append("")
        lines.append("Results")
        lines.append(bullets_to_paragraph(s.get("Results", [])))
        lines.append("")
        lines.append("Discussion")
        lines.append(bullets_to_paragraph(s.get("Discussion", [])))
        lines.append("")
        lines.append("Conclusion")
        lines.append(bullets_to_paragraph(s.get("Conclusion", [])))
        lines.append("")
        lines.append("References")
        refs = s.get("References", [])
        if not refs:
            refs = [
                "[1] AutoGen/AG2 Documentation",
                "[2] LangChain Documentation",
                "[3] LangGraph Documentation",
                "[4] CrewAI Documentation",
            ]
        for r in refs:
            lines.append(r)
        return "\n".join(lines)

    return basic_write("Analysis: outline expansion", outline)
