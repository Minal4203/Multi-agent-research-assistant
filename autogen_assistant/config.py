"""
Configuration utilities for AG2 (AutoGen) LLM setup.

Loads configuration from a JSON file named OAI_CONFIG_LIST placed in the project
root (recommended by AG2). This avoids hard‑coding API keys in code.
"""

from __future__ import annotations

import os
from typing import Optional

try:
    # AG2 exposes LLMConfig for loading config files
    from autogen import LLMConfig
except Exception:
    LLMConfig = None  # type: ignore


DEFAULT_CONFIG_FILENAME = "OAI_CONFIG_LIST"


def load_llm_config(path: Optional[str] = None):
    """
    Load LLM configuration for agents.

    - If `path` is provided, load from that file.
    - Otherwise, look for `OAI_CONFIG_LIST` in the current working directory.
    - Returns an LLMConfig object if AG2 is installed and file is present.
    - Returns None if AG2 is missing or file cannot be loaded.
    """
    resolved = path or os.path.join(os.getcwd(), DEFAULT_CONFIG_FILENAME)
    if LLMConfig is None:
        return None
    try:
        return LLMConfig.from_json(path=resolved)
    except Exception:
        return None

