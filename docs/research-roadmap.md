# Research roadmap

`program-benchmaxxing` is a collaborative research project, not just a leaderboard run.

The core project is ProgramBench performance. Extensions should attach cleanly to that core instead of becoming unrelated side quests.

## Research center

Main question:

> Can explicit behavioral-spec reconstruction and benchmark-conditioned model routing improve ProgramBench under a standard mini-SWE-agent scaffold?

Core artifact:

```text
ProgramBench task
  → behavioral probes
  → ProgramSpec IR
  → architecture plan
  → generated implementation
  → repair loop
  → submission.tar.gz
```

## Workstreams

### Workstream A: ProgramBench solver

Goal: improve score on ProgramBench using the standard evaluator and mini-SWE-agent-compatible execution.

Deliverables:

- vanilla mini-SWE-agent baseline
- staged prompting baseline
- ProgramSpec IR schema
- behavioral probe module
- spec merger module
- builder/repair module
- ablation results

### Workstream B: Benchmark-conditioned model ensemble

Goal: test whether models strong on adjacent benchmarks are better specialists for corresponding ProgramBench subskills.

Deliverables:

- model × benchmark capability matrix
- routing policy
- random-routing control
- specialist-routing experiment
- token-budget-normalized comparison

Example routing:

| ProgramBench phase | Specialist model selection signal |
|---|---|
| Probe | tool-use, CLI probing, PBE-style reasoning |
| Spec | structured reasoning, program synthesis, long-context consistency |
| Plan | DevBench/ProjectEval-style architecture planning |
| Implement | Commit0/LiveCodeBench-style code generation |
| Repair | SWE-bench/SWE-PolyBench-style patching |
| Build | SWE-CI/environment repair strength |

### Workstream C: Open multi-agent model

Goal: use the research traces and supervision from ProgramBench-style reconstruction to train or adapt an open model with stronger multi-agent behavior.

Working idea:

> A Grok-4.2-multi-agent-style open model trained on decomposed agent trajectories: probe, infer, plan, build, repair, and coordinate.

This should not be framed as merely fine-tuning on final code. The interesting data is the **trajectory structure**:

- probe plans
- command/output observations
- spec claims with evidence
- architecture rationales
- implementation decisions
- repair classifications
- re-probing triggers
- specialist handoffs

Potential training formats:

- supervised fine-tuning on successful staged trajectories
- preference data over good vs bad ProgramSpec IR claims
- verifier-guided rejection sampling
- multi-agent role-play traces
- routing-policy distillation
- repair-classification datasets

Potential model capabilities:

- disciplined tool use
- evidence-grounded specification writing
- task decomposition
- multi-agent handoff protocol
- failure diagnosis
- self-correction from executable feedback

### Workstream D: Practical applications

Goal: identify direct non-leaderboard use cases for ProgramBench methods and adjacent benchmark methods.

The practical angle matters because ProgramBench is not only an academic benchmark. It approximates real problems where source is missing, incomplete, outdated, or untrusted.

Deliverables:

- practical use-case catalog
- mapping from benchmark skill → real-world application
- demo tasks
- potential product/API shapes
- evaluation criteria outside ProgramBench score

### Workstream E: Collaboration infrastructure

Goal: make it easy for collaborators to add modules without breaking the main research claim.

Needed conventions:

- all extensions must declare which core stage they affect
- all changes must preserve strict mode compatibility
- all claims must be evaluated against baselines
- no task-specific hacks
- no evaluator modifications
- no hidden-test leakage

## Add-on policy

Add-ons are welcome if they are one of:

1. A better implementation of a core stage.
2. A new model-routing or ensemble method.
3. A new analysis/evaluation tool.
4. A practical application/demo derived from the method.
5. A training-data/model-building extension.

Add-ons should not change the core benchmark evaluator or depend on task-specific exceptions.

## Research claims hierarchy

### Claim 1: Pipeline beats direct agent

> Probe/spec/plan/build/repair beats direct coding under comparable budget.

### Claim 2: IR beats natural-language handoff

> A structured ProgramSpec IR improves downstream implementation and repair compared to freeform notes.

### Claim 3: Spec ensemble beats single spec writer

> Multi-model behavioral reconstruction discovers more correct behavior than one model.

### Claim 4: Specialist routing beats random routing

> Models selected by adjacent-benchmark strength outperform randomly assigned models under equal budget.

### Claim 5: Trajectory data trains better agentic models

> Decomposed reconstruction traces can improve open models on multi-agent/tool-use software engineering tasks.

## Recommended paper structure

1. Introduction: ProgramBench as executable-to-source reconstruction.
2. Method: behavioral probing + ProgramSpec IR + staged agent loop.
3. Benchmark transfer: adjacent benchmarks as subskill sources.
4. Ensemble: benchmark-conditioned specialist routing.
5. Experiments: baselines, ablations, full system.
6. Extensions: open multi-agent model and practical applications.
7. Limitations: cost, task variance, hidden behavior, verifier incompleteness.

## Guiding principle

> Keep the core research claim narrow, but make the project architecture extensible.

The mainline should always answer: does this improve ProgramBench credibly? Extensions can broaden the impact, but they should not blur the evaluation story.
