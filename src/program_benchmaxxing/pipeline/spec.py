"""Stage 2: Spec inference.

Takes raw evidence from probing and synthesizes a structured ProgramSpec IR.
This is where raw observations become claims with confidence scores.
"""

from __future__ import annotations

from program_benchmaxxing.ir.programspec import ProgramSpec


class SpecInferrer:
    """Infers a structured ProgramSpec from probing evidence."""

    async def infer(self, spec: ProgramSpec) -> ProgramSpec:
        """Infer claims and normalize the ProgramSpec.

        Scaffold behavior: advance the stage only.
        """
        spec.stage = "spec"
        spec.stage_history.append("spec")
        return spec
