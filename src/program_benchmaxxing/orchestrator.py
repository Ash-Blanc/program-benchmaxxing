"""Pipeline orchestration for program-benchmaxxing.

The orchestrator wires stage modules together without embedding any task-specific
logic. This makes it safe to use as the stable interface while individual stages
become more capable.
"""

from __future__ import annotations

from pathlib import Path

from program_benchmaxxing.config import RunConfig
from program_benchmaxxing.ir.programspec import ProgramSpec
from program_benchmaxxing.pipeline.build import Builder
from program_benchmaxxing.pipeline.implement import Implementer
from program_benchmaxxing.pipeline.plan import Planner
from program_benchmaxxing.pipeline.probe import Prober
from program_benchmaxxing.pipeline.repair import Repairer
from program_benchmaxxing.pipeline.spec import SpecInferrer


class PipelineOrchestrator:
    """Runs probe → spec → plan → implement → build → repair."""

    def __init__(self, config: RunConfig):
        self.config = config

    async def run(self) -> ProgramSpec:
        self.config.ensure_output_dir()

        spec = await Prober(task_id=self.config.task_id, task_dir=self.config.task_dir).probe()
        spec = await SpecInferrer().infer(spec)
        spec = await Planner().plan(spec)
        spec = await Implementer().implement(spec)
        spec = await Builder(task_dir=self.config.task_dir).build(spec)
        spec = await Repairer(max_iterations=self.config.max_repair_iterations).repair(spec)

        self.write_spec(spec, self.config.output_path)
        return spec

    @staticmethod
    def write_spec(spec: ProgramSpec, output_path: Path) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(spec.model_dump_json(indent=2) + "\n")

    @staticmethod
    def read_spec(path: Path) -> ProgramSpec:
        return ProgramSpec.model_validate_json(path.read_text())
