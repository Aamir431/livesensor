"""
Pipeline orchestration entry points.

This module exposes run_pipeline, which coordinates the high-level steps
of the data analysis process and consults a provided approval callback
between steps.
"""

from __future__ import annotations

from typing import Callable, List


def run_pipeline(dataset_path: str, approval_callback: Callable[[str], bool]) -> None:
    """Run the end-to-end pipeline with optional human approval between steps.

    Parameters
    ----------
    dataset_path: str
        Path to the dataset to analyze.
    approval_callback: Callable[[str], bool]
        Function that receives a step description and returns True to proceed
        or False to halt the pipeline.
    """
    print(f"Starting pipeline for dataset: {dataset_path}")

    # Define the high-level steps. These are placeholders and can be replaced
    # or extended as more agents and capabilities are added.
    steps: List[str] = [
        "Load dataset",
        "Validate and clean data",
        "Feature engineering",
        "Model training / analysis",
        "Generate report",
    ]

    for step_name in steps:
        if not approval_callback(f"Proceed with step: {step_name}?"):
            print(f"Pipeline stopped by user before step: {step_name}")
            return
        _execute_step(step_name)

    print("Pipeline completed successfully.")


def _execute_step(step_name: str) -> None:
    """Execute the named step. Placeholder for real agents/actions."""
    print(f"Executing: {step_name} ... done.")