"""
Simple web search tool using DuckDuckGo Instant Answer API.

This tool requires no API key and returns lightweight search results that
agents can cite. It is suitable for proof‑of‑concept evidence gathering.
"""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import List, Dict, Any


def web_search(query: str, max_results: int = 5) -> str:
    """
    Search the web via DuckDuckGo Instant Answer API and return a readable summary.

    Parameters:
    - query: search query text
    - max_results: maximum number of items to include

    Returns:
    - A plain‑text summary with top results (title + URL + snippet when available)
    """
    endpoint = "https://api.duckduckgo.com/"
    params = {
        "q": query,
        "format": "json",
        "no_html": "1",
        "skip_disambig": "1",
    }
    url = endpoint + "?" + urllib.parse.urlencode(params)

    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return f"web_search error: {e}"

    abstract = data.get("AbstractText") or ""
    related = data.get("RelatedTopics") or []

    items: List[Dict[str, Any]] = []
    for rt in related:
        if isinstance(rt, dict):
            # Some entries have nested 'Topics'
            if "Topics" in rt and isinstance(rt["Topics"], list):
                for t in rt["Topics"]:
                    if isinstance(t, dict):
                        items.append(
                            {
                                "title": t.get("Text") or "",
                                "url": t.get("FirstURL") or "",
                            }
                        )
            else:
                items.append(
                    {
                        "title": rt.get("Text") or "",
                        "url": rt.get("FirstURL") or "",
                    }
                )
        if len(items) >= max_results:
            break

    lines: List[str] = []
    lines.append(f"Query: {query}")
    if abstract:
        lines.append(f"Abstract: {abstract}")
    if items:
        lines.append("Top Results:")
        for i, it in enumerate(items[:max_results], 1):
            title = (it.get("title") or "").strip()
            url = (it.get("url") or "").strip()
            lines.append(f"{i}. {title} - {url}")
    else:
        lines.append("No related topics found.")

    return "\n".join(lines)

