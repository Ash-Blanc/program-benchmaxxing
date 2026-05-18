"""Stage 1: Behavioral probing.

Given an executable + documentation, systematically explore the binary to
discover what it does. Produces `BehaviorClaim`s backed by `Evidence`.
"""

from __future__ import annotations

from pathlib import Path

from program_benchmaxxing.ir.programspec import ProgramSpec


class Prober:
    """Systematically probes an executable to build a behavioral spec."""

    def __init__(self, task_id: str, task_dir: Path):
        self.task_id = task_id
        self.task_dir = task_dir

    async def probe(self) -> ProgramSpec:
        """Run the probing stage.

        Scaffold behavior: create an empty ProgramSpec and mark the stage. Future
        versions will run task executables and attach Evidence objects.
        """
        return ProgramSpec(
            task_id=self.task_id,
            stage="probe",
            stage_history=["probe"],
        )
