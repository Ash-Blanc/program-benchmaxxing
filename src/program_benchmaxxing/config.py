"""Configuration models for program-benchmaxxing runs."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field


class RunConfig(BaseModel):
    """Config for one ProgramBench task trajectory."""

    task_id: str = Field(description="ProgramBench task identifier")
    task_dir: Path = Field(description="Local task working directory")
    output_path: Path = Field(description="Where to write the ProgramSpec JSON artifact")
    strict_mode: bool = Field(
        default=True,
        description="Whether to enforce leaderboard-compatible assumptions: no internet, generic logic, untouched evaluator.",
    )
    max_repair_iterations: int = Field(default=3, ge=0)

    def ensure_output_dir(self) -> None:
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
