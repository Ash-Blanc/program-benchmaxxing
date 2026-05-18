from pathlib import Path

from click.testing import CliRunner

from program_benchmaxxing.cli import main


def test_schema_command() -> None:
    result = CliRunner().invoke(main, ["schema"])
    assert result.exit_code == 0
    assert "ProgramSpec" in result.output


def test_init_run_writes_spec(tmp_path: Path) -> None:
    out = tmp_path / "spec.json"
    result = CliRunner().invoke(main, ["init-run", "demo_task", "--out", str(out)])
    assert result.exit_code == 0
    assert out.exists()
    assert '"task_id": "demo_task"' in out.read_text()
