"""Stage 6: Behavioral repair.

Classifies failures and iteratively repairs implementation/spec mismatches.
"""

from __future__ import annotations

from program_benchmaxxing.ir.programspec import ProgramSpec, RepairAttempt


class Repairer:
    """Runs generic repair loops over build and behavior failures."""

    def __init__(self, max_iterations: int = 3):
        self.max_iterations = max_iterations

    async def repair(self, spec: ProgramSpec) -> ProgramSpec:
        """Run repair loop.

        Scaffold behavior: record no file changes and finish. Future versions
        should classify build errors, behavior mismatches, and missing evidence.
        """
        if spec.build_results and not spec.build_results[-1].success and self.max_iterations > 0:
            # Keep the attempt generic and explicitly marked as scaffold-only.
            spec.stage_history.append("repair:skipped-scaffold")
        spec.stage = "complete"
        spec.stage_history.append("complete")
        return spec
