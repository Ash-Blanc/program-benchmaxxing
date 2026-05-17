# Collaboration guide

`program-benchmaxxing` is intended to support multiple collaborators working on add-ons and extensions without blurring the core research claim.

## Project shape

There is one mainline:

```text
ProgramBench solver under standard evaluator + mini-SWE-agent-compatible scaffold
```

Everything else should plug into that mainline as a stage, experiment, dataset, model, or practical application.

## Contributor work categories

### 1. Core stage module

Improves one ProgramBench stage:

- probing
- spec inference
- architecture planning
- implementation
- build repair
- behavioral repair
- re-probing

Requirement: must expose inputs/outputs clearly and integrate with ProgramSpec IR.

### 2. Ensemble/routing module

Improves model selection or multi-model coordination.

Examples:

- benchmark-conditioned router
- spec-merger critic
- candidate implementation selector
- random-routing control
- cost-aware routing

Requirement: must compare against a baseline and preserve equal-budget evaluation where possible.

### 3. Model-building extension

Uses trajectories/data from the project to train or adapt open models.

Examples:

- open multi-agent model
- role-specialized adapters
- repair classifier
- ProgramSpec IR judge
- route selector

Requirement: must document data source, filtering, and evaluation tasks.

### 4. Practical application/demo

Applies the method to non-leaderboard tasks.

Examples:

- binary-to-tests
- docs-vs-behavior auditor
- legacy binary modernization
- CLI compatibility cloning
- model routing for coding agents

Requirement: must identify which benchmark skill transfers to the use case.

### 5. Analysis/evaluation tool

Improves measurement and debugging.

Examples:

- failure clustering
- trajectory visualizer
- behavior diff viewer
- token/cost dashboard
- IR quality scorer

Requirement: should not alter evaluator results.

## Extension proposal template

Use this structure for new add-ons:

```md
# Extension: <name>

## Owner

<person/team>

## Type

core-stage | ensemble-routing | model-building | practical-demo | analysis-tool

## Motivation

What problem does this solve?

## ProgramBench stage affected

Probe | Spec | Plan | Implement | Build | Debug | Re-probe | Cross-cutting

## Inputs

What does this module consume?

## Outputs

What artifact does this module emit?

## Baseline

What is it compared against?

## Evaluation

How do we know it helped?

## Strict-mode compatibility

Does it work under no internet, generic task handling, untouched evaluator?

## Risks

What could make this invalid or misleading?
```

## Strict-mode rules

Strict mode is the credibility mode.

Allowed:

- generic orchestration
- generic prompts
- ProgramSpec IR
- model routing
- behavioral probes
- generated tests
- repair loops
- candidate selection from observed behavior

Not allowed:

- ProgramBench evaluator modification
- hidden-test leakage
- task-specific special casing
- original source lookup
- internet during inference
- decompilation/source recovery shortcuts if disallowed by benchmark rules

## Research/debug mode

Research mode can include richer instrumentation:

- trajectory logs
- internet for literature/model research outside inference
- failure clustering
- prompt iteration
- manual inspection
- ablation dashboards

Research mode findings must be converted back into strict-mode-compatible changes before leaderboard claims.

## Naming convention

Suggested module names:

```text
probe/<name>
spec/<name>
plan/<name>
build/<name>
repair/<name>
route/<name>
model/<name>
apps/<name>
eval/<name>
```

## Collaboration principle

> Extensions should expand the project surface area without weakening the central evaluation story.

If an add-on cannot explain how it helps ProgramBench, trains a better ProgramBench-adjacent model, or demonstrates a practical use of the same capability, it should probably live outside the repo.
