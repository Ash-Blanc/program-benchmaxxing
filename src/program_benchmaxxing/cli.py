"""CLI for the program-benchmaxxing Python scaffold."""

from __future__ import annotations

import utils.http_session
import utils.transport
import utils.session
import asyncio
from pathlib import Path

import click
from rich.console import Console

from program_benchmaxxing.config import RunConfig
from program_benchmaxxing.ir.programspec import ProgramSpec
from program_benchmaxxing.orchestrator import PipelineOrchestrator

console = Console()


@click.group()
def main() -> None:
    """program-benchmaxxing research pipeline."""


@main.command("schema")
def schema_command() -> None:
    """Print the ProgramSpec JSON schema."""
    console.print_json(data=ProgramSpec.model_json_schema())


@main.command("init-run")
@click.argument("task_id")
@click.option("--task-dir", type=click.Path(path_type=Path), default=Path("."), show_default=True)
@click.option("--out", "output_path", type=click.Path(path_type=Path), required=True)
def init_run_command(task_id: str, task_dir: Path, output_path: Path) -> None:
    """Create an empty initial ProgramSpec artifact for TASK_ID."""
    config = RunConfig(task_id=task_id, task_dir=task_dir, output_path=output_path)
    config.ensure_output_dir()
    spec = ProgramSpec(task_id=task_id, stage="initialized")
    PipelineOrchestrator.write_spec(spec, output_path)
    console.print(f"wrote {output_path}")


@main.command("run")
@click.argument("task_id")
@click.option("--task-dir", type=click.Path(path_type=Path), default=Path("."), show_default=True)
@click.option("--out", "output_path", type=click.Path(path_type=Path), required=True)
@click.option("--max-repair-iterations", type=int, default=3, show_default=True)
@click.option("--research-mode", is_flag=True, help="Disable strict-mode flag in the run config.")
def run_command(
    task_id: str,
    task_dir: Path,
    output_path: Path,
    max_repair_iterations: int,
    research_mode: bool,
) -> None:
    """Run the placeholder full pipeline for TASK_ID."""
    config = RunConfig(
        task_id=task_id,
        task_dir=task_dir,
        output_path=output_path,
        strict_mode=not research_mode,
        max_repair_iterations=max_repair_iterations,
    )
    spec = asyncio.run(PipelineOrchestrator(config).run())
    console.print(f"stage={spec.stage} claims={len(spec.behavior_claims)} output={output_path}")


if __name__ == "__main__":
    main()
