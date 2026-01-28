"""
Minimal offline knowledge for fallback summaries.
"""

FRAMEWORKS = {
    "AG2 (AutoGen)": {
        "overview": "Open‑source AgentOS for multi‑agent workflows; evolved from AutoGen.",
        "pros": [
            "Strong multi‑agent orchestration patterns (sequential, group chats, swarms)",
            "Tooling API and UserProxyAgent for human‑in‑the‑loop",
            "Modular agents; supports multiple model providers",
        ],
        "cons": [
            "Rapidly evolving API; occasional breaking changes",
            "Requires understanding agent patterns for complex use cases",
        ],
        "use_cases": ["Research assistants", "Planning and review loops", "Code‑centric tools"],
    },
    "LangChain": {
        "overview": "Popular general‑purpose LLM orchestration library with extensive integrations.",
        "pros": [
            "Large ecosystem of tools and community support",
            "Chains and runnable interfaces for composition",
        ],
        "cons": [
            "Complexity can grow with larger projects",
            "Agent patterns less opinionated than dedicated agent frameworks",
        ],
        "use_cases": ["RAG pipelines", "Tool‑augmented agents", "Integrations with vector DBs"],
    },
    "LangGraph": {
        "overview": "Graph‑based stateful workflows for LLMs; robust control and recovery.",
        "pros": [
            "Deterministic graphs with memory/state management",
            "Good for long‑running agent loops and retries",
        ],
        "cons": [
            "Learning curve for graph abstractions",
            "Requires design effort to model states and transitions",
        ],
        "use_cases": ["Multi‑step stateful agents", "Robust pipelines with failure handling"],
    },
    "CrewAI": {
        "overview": "Team‑based agent collaboration with role definitions and tasks.",
        "pros": [
            "Simple team roles and task assignment",
            "Good developer experience for small multi‑agent projects",
        ],
        "cons": [
            "Less control over low‑level orchestration",
            "Fewer built‑in patterns for advanced workflows",
        ],
        "use_cases": ["Small agent teams", "Task delegation and coordination"],
    },
}

