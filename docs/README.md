# program-benchmaxxing docs

`program-benchmaxxing` is a research/engineering project for improving ProgramBench performance by treating ProgramBench as a composite benchmark rather than a single coding task.

The working thesis:

> ProgramBench is executable-to-source reconstruction. The winning approach is not just stronger code generation; it is disciplined behavioral archaeology: probe the binary, infer the spec, design architecture, implement, build, debug, and re-probe when behavior is missing.

## Docs

- [Project thesis](./project-thesis.md) — core strategy, decomposition, and why it could beat direct agents.
- [Benchmark map](./benchmark-map.md) — related benchmarks and which ProgramBench subskill each one maps to.
- [System architecture](./system-architecture.md) — proposed `program-benchmaxxing` pipeline, model ensemble strategy, and `ProgramSpec IR`.
- [Evaluation and harness](./evaluation-and-harness.md) — mini-SWE-agent, ProgramBench evaluator, submission format, and constraints.
- [Research roadmap](./research-roadmap.md) — collaborative workstreams, open multi-agent model direction, and claims hierarchy.
- [Practical applications](./practical-applications.md) — direct use cases for ProgramBench and adjacent benchmark methods.
- [Collaboration guide](./collaboration.md) — extension categories, proposal template, and strict-mode rules.
- [FAQ](./faq.md) — important answers from the discussion.

## One-line positioning

> Under the standard mini-SWE-agent scaffold, benchmark-conditioned model routing and explicit behavioral-spec reconstruction improve ProgramBench performance.

## Non-goals

- Do not tune or exploit the ProgramBench evaluator.
- Do not use task-specific hacks.
- Do not retrieve original source code.
- Do not use internet during inference.
- Do not make the claim depend on a custom benchmark harness.

The credible version of the project keeps the evaluator untouched and treats mini-SWE-agent as the fixed execution substrate while improving the model-side policy/orchestration.
