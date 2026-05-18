"""Stage 4: Implementation generation.

Generates the candidate source tree from ProgramSpec + ArchitecturePlan.
"""

from __future__ import annotations

from program_benchmaxxing.ir.programspec import Implementation, ProgramSpec


class Implementer:
    """Generates source files for a candidate implementation."""

    async def implement(self, spec: ProgramSpec) -> ProgramSpec:
        """Attach an empty implementation placeholder.

        Future implementations will call coding agents/model adapters here.
        """
        if spec.implementation is None:
            spec.implementation = Implementation()
        spec.stage = "implement"
        spec.stage_history.append("implement")
        return spec
