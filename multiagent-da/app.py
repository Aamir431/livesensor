"""
Entry point for the Multi-Agent Data Analysis project.

This script prints a welcome message, parses user-provided arguments,
and triggers the orchestration pipeline while integrating human approval
between steps via an intervention callback.
"""

from __future__ import annotations

import argparse
from typing import Callable

from orchestration.run import run_pipeline
from orchestration.intervention import approve_step


def main() -> None:
    """Parse arguments, print a welcome banner, and run the pipeline.

    The pipeline is executed with a pluggable approval callback so that
    user approval can be prompted between steps. Use --auto-approve for
    unattended runs.
    """
    # Always greet the user when the script runs
    print("=== Multi-Agent Data Analysis Orchestrator ===")

    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description="Run the multi-agent data analysis orchestration pipeline."
    )
    parser.add_argument(
        "-d",
        "--dataset",
        required=True,
        help="Path to the dataset file or directory to analyze.",
    )
    parser.add_argument(
        "--auto-approve",
        action="store_true",
        help="Automatically approve all steps without prompting.",
    )
    args = parser.parse_args()

    # Choose approval strategy (human-in-the-loop by default)
    approval_callback: Callable[[str], bool]
    if args.auto_approve:
        approval_callback = lambda _msg: True
    else:
        approval_callback = approve_step

    # Kick off the orchestration pipeline
    run_pipeline(dataset_path=args.dataset, approval_callback=approval_callback)


if __name__ == "__main__":
    main()