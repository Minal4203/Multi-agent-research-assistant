"""
User agent (human proxy) built on AutoGen's UserProxyAgent.

Responsibilities:
- Initiate the research task
- Optionally execute code produced by other agents
- Provide human input when needed
"""

from __future__ import annotations

from typing import Optional, Dict, Any

try:
    from autogen import UserProxyAgent
except Exception:
    UserProxyAgent = None  # type: ignore


def create_user_agent(
    name: str = "user",
    code_execution: bool = False,
    work_dir: str = "workspace",
    use_docker: bool = False,
    llm_config: Optional[Any] = None,
):
    """
    Create a UserProxyAgent with optional code execution.

    Parameters:
    - name: agent name
    - code_execution: enable automatic execution of Python code blocks
    - work_dir: directory for code execution workspace
    - use_docker: run code in Docker (requires Docker installed)
    - llm_config: optional LLMConfig enabling LLM replies when not executing code
    """
    if UserProxyAgent is None:
        raise RuntimeError("AutoGen (AG2) not installed. Install with: pip install \"ag2[openai]\"")

    code_execution_config: Optional[Dict[str, Any]]
    if code_execution:
        code_execution_config = {
            "work_dir": work_dir,
            "use_docker": use_docker,
        }
    else:
        code_execution_config = False

    return UserProxyAgent(
        name=name,
        code_execution_config=code_execution_config,
        llm_config=llm_config,
    )
