"""ProgramSpec IR — the intermediate representation shared across pipeline stages.

ProgramSpec is a structured behavioral specification inferred from probing an
executable. It is the handoff artifact between probe → spec → plan → implement.
Every claim in a ProgramSpec must be grounded in observed executable behavior.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class Evidence(BaseModel):
    """A single piece of behavioral evidence gathered from running the executable."""

    command: str = Field(description="Full command + args executed")
    input: str | None = Field(default=None, description="stdin fed to the process")
    observed_stdout: str = Field(description="Captured stdout")
    observed_stderr: str = Field(description="Captured stderr")
    observed_exit_code: int = Field(description="Exit code")
    notes: str | None = Field(default=None, description="Observations about this run")


class BehaviorClaim(BaseModel):
    """A claim about what the executable does under certain conditions."""

    trigger_description: str = Field(description="When does this behavior occur (flags, inputs, env)?")
    expected_output_description: str = Field(description="What output/effect is expected?")
    evidence: list[Evidence] = Field(default_factory=list, description="Evidence backing this claim")
    confidence: float = Field(
        default=0.0, ge=0.0, le=1.0, description="How confident the agent is in this claim (0-1)"
    )


class CLIInterface(BaseModel):
    """Inferred CLI interface (flags, subcommands, positional args)."""

    subcommands: list[str] = Field(default_factory=list)
    flags: list[str] = Field(default_factory=list)
    positional_args: list[str] = Field(default_factory=list)
    usage_pattern: str | None = Field(default=None, description="Observed usage string")


class ArchitecturalComponent(BaseModel):
    """A planned module/file/component in the target implementation."""

    name: str = Field(description="Component name (e.g. parser, cli, utils)")
    description: str = Field(description="What this component does")
    likely_file: str = Field(description="Suggested filename")
    dependencies: list[str] = Field(default_factory=list, description="Other components this depends on")
    language: str | None = Field(default=None, description="Target language if known")


class ArchitecturePlan(BaseModel):
    """The architecture plan inferred from behavior + documentation."""

    language: str = Field(description="Target implementation language")
    entry_point: str = Field(description="Entry point filename (e.g. main.go, src/main.rs)")
    build_system: str = Field(description="Build system (e.g. cargo, go modules, make, cmake)")
    components: list[ArchitecturalComponent] = Field(default_factory=list)
    external_dependencies: list[str] = Field(default_factory=list, description="Third-party packages/libraries")


class BuildResult(BaseModel):
    """Result of a build attempt."""

    success: bool
    command: str
    stdout: str
    stderr: str
    exit_code: int


class ImplementationFile(BaseModel):
    """A single file in the implementation."""

    path: str = Field(description="Relative path within the project")
    content: str = Field(description="File contents")


class Implementation(BaseModel):
    """The full implementation — a set of files."""

    files: list[ImplementationFile] = Field(default_factory=list)
    build_system_files: list[ImplementationFile] = Field(default_factory=list)


class ProgramSpec(BaseModel):
    """The complete ProgramSpec — all knowledge gathered about an executable."""

    task_id: str = Field(description="ProgramBench task identifier")
    language: str | None = Field(default=None, description="Inferred target language")
    cli_interface: CLIInterface = Field(default_factory=CLIInterface)
    behavior_claims: list[BehaviorClaim] = Field(default_factory=list)
    architecture: ArchitecturePlan | None = Field(default=None)
    implementation: Implementation | None = Field(default=None)
    build_results: list[BuildResult] = Field(default_factory=list)

    # Pipeline stage tracking
    stage: str = Field(default="probe", description="Current pipeline stage")
    stage_history: list[str] = Field(default_factory=list, description="Stages traversed")


class RepairAttempt(BaseModel):
    """A single repair attempt — what was changed and what happened."""

    iteration: int = Field(description="Repair iteration number")
    error_type: str = Field(description="build_error | behavior_mismatch | missing_edge_case")
    description: str = Field(description="What was wrong")
    fix_strategy: str = Field(description="How the agent tried to fix it")
    files_changed: list[str] = Field(default_factory=list)
    build_result: BuildResult | None = Field(default=None)
    behavior_test_result: str | None = Field(default=None)
    success: bool = Field(default=False)
