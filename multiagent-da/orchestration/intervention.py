"""
Human-in-the-loop intervention helpers.

Provides approve_step, which prompts the user for confirmation before
continuing to the next pipeline step. Supports an environment-variable
escape hatch for unattended runs.
"""

from __future__ import annotations

import os


def approve_step(message: str) -> bool:
    """Prompt the user to approve or reject the next step.

    If the environment variable AUTO_APPROVE is set to a truthy value
    ("1", "true", or "yes"), the function returns True without prompting.
    """
    auto_env = os.getenv("AUTO_APPROVE", "").strip().lower()
    if auto_env in {"1", "true", "yes"}:
        print(f"[auto-approve] {message}")
        return True

    while True:
        reply = input(f"{message} [y/n]: ").strip().lower()
        if reply in {"y", "yes"}:
            return True
        if reply in {"n", "no"}:
            return False
        print("Please respond with 'y' or 'n'.")