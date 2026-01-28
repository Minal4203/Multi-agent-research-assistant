"""
CLI entry for the multi‑agent research assistant.
"""

from __future__ import annotations

import argparse
import sys
from typing import Optional

from autogen_assistant.orchestrator.sequential import run_pipeline


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    """
    Parse command line arguments.
    """
    p = argparse.ArgumentParser(description="Multi‑Agent Research Assistant (AutoGen/AG2)")
    p.add_argument(
        "--task",
        required=True,
        help="Research task, e.g., 'Compare LLM agent frameworks and recommend one.'",
    )
    p.add_argument(
        "--config",
        default=None,
        help="Path to OAI_CONFIG_LIST. Defaults to ./OAI_CONFIG_LIST if omitted.",
    )
    p.add_argument(
        "--turns",
        type=int,
        default=6,
        help="Max conversation turns per stage.",
    )
    p.add_argument(
        "--exec",
        action="store_true",
        help="Enable code execution by the User agent (optional).",
    )
    return p.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    """
    Run the pipeline and print the final report.
    """
    args = parse_args(argv)
    try:
        result = run_pipeline(
            task=args.task,
            llm_config_path=args.config,
            max_turns_per_stage=args.turns,
            enable_code_execution=args.exec,
        )
    except RuntimeError as e:
        print(f"\nError: {e}\n")
        print(
            "Install AG2 and create an OAI_CONFIG_LIST file to enable LLMs:\n"
            '  pip install "ag2[openai]"\n'
            "  echo '[{\"model\":\"gpt-5\",\"api_key\":\"YOUR_KEY\"}]' > OAI_CONFIG_LIST\n"
        )
        return 1

    print("\n=== Research Summary ===\n")
    print(result["research_summary"] or "(empty)")
    print("\n=== Analysis Summary ===\n")
    print(result["analysis_summary"] or "(empty)")
    print("\n=== Final Report ===\n")
    print(result["final_report"] or "(empty)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
