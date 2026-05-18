# program-benchmaxxing

Research project for improving ProgramBench by treating it as a composite benchmark: behavioral probing, spec reconstruction, architecture planning, implementation, build repair, and behavioral debugging.

Core thesis:

> Under the standard mini-SWE-agent scaffold, benchmark-conditioned model routing and explicit behavioral-spec reconstruction improve ProgramBench performance.

## Docs

- [Project thesis](docs/project-thesis.md)
- [Benchmark map](docs/benchmark-map.md)
- [System architecture](docs/system-architecture.md)
- [Evaluation and harness](docs/evaluation-and-harness.md)
- [Research roadmap](docs/research-roadmap.md)
- [Practical applications](docs/practical-applications.md)
- [Collaboration guide](docs/collaboration.md)
- [FAQ](docs/faq.md)

## Python scaffold

The `src/` directory is a standalone uv Python project for the research pipeline:

```bash
cd src
uv sync --extra dev
uv run pytest -q
uv run benchmaxx schema
```

It currently provides the skeleton for:

```txt
probe → spec → plan → implement → build → repair
```

with a shared `ProgramSpec` IR, CLI entrypoints, and tests.

## Status

Early research planning/prototyping stage.
