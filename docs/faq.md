# FAQ

## What is `program-benchmaxxing`?

`program-benchmaxxing` is the working title for an attempt to improve ProgramBench performance by treating ProgramBench as a composition of subskills rather than as one monolithic coding benchmark.

The core idea is to borrow methods from adjacent benchmarks that isolate those subskills, then compose them into a ProgramBench-specific agent strategy.

## What does ProgramBench actually test?

ProgramBench gives an agent a compiled binary and documentation. The agent must rebuild a complete source codebase that reproduces the original program's behavior.

It tests:

- behavioral probing
- specification inference
- architecture design
- full-project implementation
- build/dependency setup
- iterative behavioral debugging

## Why is ProgramBench different from SWE-bench?

SWE-bench gives an existing repository and asks the agent to patch it. ProgramBench gives no source code and no skeleton. The agent must infer both behavior and architecture before implementation.

SWE-bench is mostly repair. ProgramBench is reconstruction.

## What is the main thesis?

> ProgramBench is a meta-problem composed of benchmark-aligned sub-problems.

If each stage maps to a related benchmark family, then methods/models strong on those related benchmarks can be reused or routed into the corresponding ProgramBench stage.

## What are the main ProgramBench stages?

```text
Probe → Spec → Plan → Implement → Build → Debug → Re-probe
```

Or, more explicitly:

1. behavioral probing
2. specification reconstruction
3. architecture planning
4. skeleton/full implementation
5. build system and dependency resolution
6. behavioral debugging and repair
7. feedback to probing when behavior was missed

## Which adjacent benchmarks matter most?

| ProgramBench stage | Related benchmark family |
|---|---|
| probing/spec discovery | PBEBench, fuzzing, program synthesis, CLI tasks |
| architecture planning | DevBench, ProjectEval |
| implementation | Commit0, ProjDevBench, LiveCodeBench |
| repair/debugging | SWE-bench, SWE-PolyBench, FeatureBench |
| build/CI loops | SWE-CI, environment setup benchmarks |
| holistic evaluation | SWE-Compass, OmniCode, Hybrid-Gym |

## Should we train or top every related benchmark first?

No. That is too expensive and indirect.

Better:

> Mine adjacent benchmarks for their winning methods, convert those methods into modules, and evaluate whether the composed system transfers to ProgramBench.

## What is the unique edge over generic agents?

Generic agents often collapse the task into:

```text
read docs → generate code → run tests → patch
```

`program-benchmaxxing` forces a more disciplined loop:

```text
probe behavior → infer spec → plan architecture → implement → build → debug → re-probe
```

The edge is structured behavioral archaeology before code generation.

## What is `ProgramSpec IR`?

`ProgramSpec IR` is the proposed intermediate representation between probing and implementation.

It should contain:

- observed commands
- stdout/stderr/exit codes
- inferred flags and subcommands
- input/output formats
- error behavior
- edge cases
- architecture plan
- generated verification tests
- evidence for each claim

It is the main interface between agent stages.

## Why is the IR important?

Without a structured IR, every stage talks through vague natural language. That causes hallucinated specs, lost edge cases, and weak handoffs.

The IR makes the pipeline testable:

- probe quality can be measured
- spec claims can be traced to evidence
- architecture decisions can cite inferred behavior
- repair failures can route back to missing spec vs implementation bug

## What is the strongest ensemble idea?

Do not ensemble final code first. Ensemble the spec first.

ProgramBench failures often happen before implementation:

- missed flags
- wrong output formatting
- incomplete error behavior
- misunderstood input grammar
- missing subcommands

Multiple models may notice different behaviors. A spec-merger can combine evidence-grounded claims into a better canonical ProgramSpec IR.

## What ensemble designs are worth testing?

### Stage-specialist ensemble

Each model owns one stage:

```text
Probe Model → Spec Model → Architect Model → Builder Model → Repair Model
```

### Candidate-diversity ensemble

Multiple models independently infer specs/plans/edge cases, then a critic merges them into canonical IR.

### Competitive implementation ensemble

Multiple models generate candidate implementations, then the system selects using behavioral tests against the executable oracle.

## How do we avoid naive ensemble failure?

Every claim must be grounded in executable evidence.

Rule:

> No evidence, no promotion into canonical spec.

A model saying “this probably supports JSON” is not enough. It must include the command run, stdout, stderr, and exit code.

## Do we have to use mini-SWE-agent?

For credibility, yes: use mini-SWE-agent as the baseline scaffold/execution substrate because the ProgramBench leaderboard uses it.

But mini-SWE-agent is not the evaluator. ProgramBench evaluates submitted tarballs.

## What exactly does the ProgramBench evaluator expect?

A run directory like:

```text
my-agent-run/
├── task_id_1/
│   └── submission.tar.gz
├── task_id_2/
│   └── submission.tar.gz
└── ...
```

Then:

```bash
uv run programbench eval /path/to/my-agent-run
uv run programbench info /path/to/my-agent-run
```

## Is this a harness project or a model project?

Mostly model/orchestration.

The clean framing:

```text
mini-SWE-agent = constant executor
program-benchmaxxing = model-side policy/orchestration
ProgramBench evaluator = untouched judge
```

We should optimize what happens inside the agent trajectory, not modify the judge.

## What should we avoid?

Avoid:

- evaluator changes
- task-specific hacks
- curated per-task wrappers
- source retrieval
- decompilation-based shortcuts
- internet during inference
- hidden test exploitation
- claims that depend on a custom benchmark harness

These hurt the credibility of the result.

## What can we optimize?

Allowed and valuable:

- model choice
- prompt strategy
- stage-specific prompts
- model routing
- multi-model spec ensemble
- ProgramSpec IR
- tool-use strategy
- behavioral probes
- generated golden tests
- output comparison
- repair loops
- failure classification

## What is the best first spike?

Build a behavioral probe harness.

Given a ProgramBench binary and docs, it should run systematic probes and emit ProgramSpec IR.

Minimum probes:

- no args
- `--help`
- `-h`
- invalid args
- discovered subcommands
- mutated flags
- sample inputs
- stdout/stderr/exit code capture

## What is the second spike?

Given a manually cleaned ProgramSpec IR, make an agent generate a complete source implementation that compiles and passes generated golden tests.

This tests whether the IR is actually useful for code generation.

## What is the third spike?

Build the repair loop.

Given original binary and candidate implementation, compare outputs and classify the failure as:

- missing spec behavior
- wrong architecture
- implementation bug
- build/runtime issue
- formatting mismatch

Then route back to the right stage.

## What ablations should we run?

| Variant | Purpose |
|---|---|
| single best open model | baseline |
| vanilla mini-SWE-agent | scaffold baseline |
| mini-SWE-agent + staged prompting | tests decomposition |
| probing only | tests value of behavior discovery |
| ProgramSpec IR | tests structured handoff |
| multi-model spec ensemble | tests spec diversity |
| stage-specialist ensemble | tests benchmark-conditioned routing |
| random model routing | controls whether specialist routing matters |
| full system | final composed agent |

## What result would be most convincing?

Specialist routing beats random routing under equal token budget.

That would validate the thesis that adjacent benchmark performance is useful as a routing signal, not just as a generic model ranking.

## What is the final positioning?

Paper-style:

> Benchmark-Conditioned Model Ensembles for Executable-to-Source Reconstruction

Internal/project style:

> program-benchmaxxing

Claim:

> Under the standard mini-SWE-agent scaffold, benchmark-conditioned model routing and explicit behavioral-spec reconstruction improve ProgramBench performance.

## Is this only a ProgramBench leaderboard project?

No. It should be structured as a collaborative research project.

The leaderboard score is the clean central evaluation, but the broader project can support:

- add-on modules for each stage
- practical applications of executable-to-source reconstruction
- adjacent-benchmark method transfer
- dataset generation from agent trajectories
- an open multi-agent model trained from these traces

The rule is that extensions should not weaken the core evaluation story.

## What is the open model extension idea?

A possible extension is an open Grok-4.2-multi-agent-style model trained from `program-benchmaxxing` trajectories.

The valuable data is not just final code. It includes:

- probe plans
- command/output observations
- evidence-grounded spec claims
- architecture rationales
- repair classifications
- re-probing decisions
- model handoffs
- successful vs failed trajectories

This could train a model that is better at coordinated software reconstruction and evidence-grounded agent behavior.

## What practical applications could come from this?

Direct use cases include:

- legacy binary modernization
- CLI compatibility cloning
- binary-to-tests generation
- docs-vs-behavior auditing
- software migration assistants
- black-box API/client reconstruction
- agentic QA for developer tools
- model routing for coding-agent stacks

These applications reuse the same core skills: probing behavior, reconstructing specs, generating implementations, and repairing against executable feedback.
