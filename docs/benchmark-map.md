# Benchmark map

This document maps ProgramBench subskills to adjacent benchmark families and methods worth borrowing.

## What ProgramBench tests

ProgramBench tests whether an agent can rebuild a program from only binary behavior and documentation. The important skills are:

- software architecture decisions
- exploratory probing of binary behavior
- full-project code generation
- build system and dependency management
- iterative write/compile/debug loops
- multi-language generalization

## Tier 1: Closest relatives — build from scratch

| Benchmark | What it tests | Transfer to ProgramBench |
|---|---|---|
| Commit0 | Implement library functions/classes from skeletons | from-scratch implementation, test-driven generation |
| DevBench | Build full projects from PRDs/UML | architecture planning and project decomposition |
| ProjDevBench | End-to-end project development from prompts | full-codebase generation and project-level structure |
| ProjectEval | Project-level code generation | automated evaluation of complete generated projects |

Key distinction: ProgramBench provides no skeleton and no prescribed architecture. The agent must infer structure from observed behavior.

## Tier 2: Issue resolution and repair

| Benchmark | What it tests | Transfer to ProgramBench |
|---|---|---|
| SWE-bench | Fix real GitHub issues in existing repos | debugging, localization, patch generation |
| SWE-PolyBench | Multi-language SWE-bench-style repair | language-agnostic debugging across Rust/Go/C/etc. |
| SWE-CI | Maintain codebases through CI | build/test/repair loops |
| SWE Atlas | Q&A, test writing, refactoring | behavioral test generation and code comprehension |
| SWE Context Bench | Large-codebase context use | managing context across generated project state |

## Tier 3: Feature development and complex coding

| Benchmark | What it tests | Transfer to ProgramBench |
|---|---|---|
| FeatureBench | Implement complex features in existing repos | multi-step, multi-file development |
| Hybrid-Gym | Diverse real-world coding tasks | agent generalization and robust tool use |
| OmniCode | End-to-end SE task evaluation | broad software engineering skill coverage |
| CoCo-Bench | Generation, maintenance, comprehension | full-spectrum coding abilities |
| AInsteinBench | Coding agents in scientific repos | high-complexity domain-rich codebases |

## Behavioral probing analogues

ProgramBench's most unique stage is behavioral probing: the agent must run the binary with many inputs/flags and infer what the program does.

Related areas:

- PBEBench / programming by examples
- fuzzing
- CLI benchmark tasks
- program synthesis from I/O examples
- property-based testing
- differential testing

Borrowed methods:

- systematic CLI probing
- hypothesis-driven input generation
- falsification loops
- edge-case search
- golden-test generation from observed behavior
- output clustering and command grammar inference

## Learning roadmap

A useful progression for building capability toward ProgramBench:

1. SWE-bench — codebase navigation and issue repair
2. SWE-PolyBench / SWE-CI — multi-language and CI-driven iteration
3. FeatureBench / Hybrid-Gym — multi-step multi-file development
4. Commit0 / DevBench — from-scratch project generation with some structure
5. ProgramBench — no source, no skeleton, behavior-first reconstruction

## Design implication

Do not try to literally top every adjacent benchmark first. Instead:

> Mine adjacent benchmarks for winning methods, turn those methods into modules, and evaluate whether the composed system transfers to ProgramBench.
