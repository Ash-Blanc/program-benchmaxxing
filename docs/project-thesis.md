# Project thesis

## Title

**program-benchmaxxing**

## Core idea

ProgramBench should be treated as a meta-problem composed of sub-problems, where each sub-problem corresponds to a related benchmark family with existing high-performing methods.

Instead of asking:

> How do we make one model better at ProgramBench?

Ask:

> What are the latent sub-benchmarks inside ProgramBench, and which methods/models are already strong at each one?

## ProgramBench mental model

ProgramBench gives an agent:

- a compiled executable binary
- documentation
- a cleanroom environment

The agent must produce:

- a complete source codebase
- build/dependency files
- behaviorally equivalent executable output
- a packaged `submission.tar.gz`

This is closer to **executable-to-source reconstruction** than normal code generation.

## Decomposition

```text
ProgramBench Score = f(Probe, Spec, Plan, Implement, Build, Debug)
```

| Stage | Role | Output |
|---|---|---|
| Probe | Explore binary/docs behavior | command/output traces, edge cases |
| Spec | Infer behavioral rules | structured behavioral spec |
| Plan | Design architecture | files, modules, interfaces, dependencies |
| Implement | Generate source | candidate codebase |
| Build | Make it compile/run | build scripts and dependency setup |
| Debug | Compare and repair | behaviorally closer implementation |

## Why this is differentiated

Most agents attack ProgramBench like this:

```text
read docs → generate code → run tests → patch
```

`program-benchmaxxing` attacks it like this:

```text
reverse engineer behavior → infer spec → design architecture → implement → build → debug → re-probe → patch
```

The central bet is that ProgramBench failures happen upstream of code generation. If the agent does not discover the true behavior, even excellent code generation faithfully builds the wrong thing.

## Research hypothesis

> A staged agent with explicit behavioral probing and intermediate specification reconstruction will outperform direct coding agents on ProgramBench, even with the same base model and comparable token budget.

## Strongest claim to test

> Related benchmark performance is useful not as a scalar ranking, but as a routing signal for ProgramBench submodules.

That means a model strong on SWE-bench is not automatically the best ProgramBench model. It may be the best repair-stage model. A model strong at long-context planning may be better for architecture/spec. A model strong on from-scratch code generation may be best for implementation.

## Key phrase

> ProgramBench is less about raw coding ability and more about disciplined behavioral archaeology.
