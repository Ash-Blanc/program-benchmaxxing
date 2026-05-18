"""Stage 3: Architecture planning.

Turns a behavioral ProgramSpec into an implementation plan: language, files,
components, entrypoint, build system, and dependencies.
"""

from __future__ import annotations

from program_benchmaxxing.ir.programspec import ArchitecturePlan, ProgramSpec


class Planner:
    """Plans the target implementation architecture."""

    async def plan(self, spec: ProgramSpec) -> ProgramSpec:
        """Attach a placeholder architecture plan.

        Future implementations should infer this from docs + behavior evidence.
        """
        if spec.architecture is None:
            spec.architecture = ArchitecturePlan(
                language=spec.language or "unknown",
                entry_point="unknown",
                build_system="unknown",
            )
        spec.stage = "plan"
        spec.stage_history.append("plan")
        return spec
