"""Stage 5: Build and packaging.

Builds the candidate project and records build output for repair/debug stages.
"""

from __future__ import annotations

from pathlib import Path

from program_benchmaxxing.ir.programspec import BuildResult, ProgramSpec


class Builder:
    """Builds the generated implementation."""

    def __init__(self, task_dir: Path):
        self.task_dir = task_dir

    async def build(self, spec: ProgramSpec) -> ProgramSpec:
        """Run a build attempt.

        Scaffold behavior: record a skipped build. Future implementations should
        run the task-specific build command inside the mini-SWE-agent/ProgramBench
        environment and capture stdout/stderr.
        """
        spec.build_results.append(
            BuildResult(
                success=False,
                command="<not-run: scaffold>",
                stdout="",
                stderr="Build stage scaffold only; no command executed.",
                exit_code=1,
            )
        )
        spec.stage = "build"
        spec.stage_history.append("build")
        return spec
