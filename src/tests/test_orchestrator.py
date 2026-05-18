from pathlib import Path

import pytest

from program_benchmaxxing.config import RunConfig
from program_benchmaxxing.orchestrator import PipelineOrchestrator


@pytest.mark.anyio
async def test_pipeline_orchestrator_writes_complete_spec(tmp_path: Path) -> None:
    out = tmp_path / "run" / "spec.json"
    config = RunConfig(task_id="demo_task", task_dir=tmp_path, output_path=out)

    spec = await PipelineOrchestrator(config).run()

    assert spec.task_id == "demo_task"
    assert spec.stage == "complete"
    assert spec.stage_history[:6] == ["probe", "spec", "plan", "implement", "build", "repair:skipped-scaffold"]
    assert out.exists()
