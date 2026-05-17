# System architecture

`program-benchmaxxing` should be a model-side strategy/orchestration layer around the standard ProgramBench task environment and mini-SWE-agent scaffold.

## High-level loop

```text
Binary + Docs
      ↓
Multi-model Probe Ensemble
      ↓
Evidence-grounded ProgramSpec IR
      ↓
Architecture Specialist
      ↓
Codegen Specialist
      ↓
SWE-style Repair Specialist
      ↓
behavioral mismatch?
      ↓ yes
back to Probe Ensemble
```

The loop is important. If a candidate implementation fails, the system should not blindly patch. It should ask whether the failure came from:

- missing behavior in the spec
- wrong inferred architecture
- wrong implementation
- build/dependency issue
- output formatting mismatch

## ProgramSpec IR

The most important artifact is the interface between probing and building. A useful schema should preserve evidence for every inferred claim.

Example shape:

```json
{
  "program_identity": {
    "language_guess": "python|rust|go|c|unknown",
    "program_type": "cli|library|server|tool",
    "entrypoints": []
  },
  "observed_behavior": [
    {
      "command": "./target --help",
      "stdout": "...",
      "stderr": "...",
      "exit_code": 0,
      "hypothesis": "program exposes subcommands"
    }
  ],
  "inferred_spec": {
    "commands": [],
    "flags": [],
    "input_formats": [],
    "output_formats": [],
    "edge_cases": [],
    "error_behavior": []
  },
  "architecture_plan": {
    "files": [],
    "modules": [],
    "data_models": [],
    "dependencies": []
  },
  "verification_suite": {
    "golden_tests": [],
    "fuzz_tests": [],
    "regression_tests": []
  }
}
```

## Evidence rule

Every ensemble artifact should be grounded in executable evidence.

Bad:

```json
{
  "claim": "--json outputs JSON",
  "confidence": 0.9
}
```

Good:

```json
{
  "claim": "Passing --json outputs compact JSON to stdout",
  "confidence": 0.92,
  "evidence": [
    {
      "command": "./program --json sample.txt",
      "stdout": "{\"items\":[]}",
      "stderr": "",
      "exit_code": 0
    }
  ],
  "proposed_by": ["model_a", "model_c"]
}
```

No evidence, no promotion into canonical spec.

## Ensemble strategies

### 1. Stage-specialist ensemble

Each model owns one phase.

```text
Probe Model → Spec Model → Architect Model → Builder Model → Repair Model
```

Use related benchmark strength as a routing signal:

| ProgramBench phase | Specialist signal |
|---|---|
| Probe | reasoning/tool-use/PBE strength |
| Spec | program synthesis and structured reasoning |
| Architecture | long-context planning / DevBench-style strength |
| Implementation | Commit0 / LiveCodeBench / codegen strength |
| Repair | SWE-bench / SWE-PolyBench strength |
| Build | shell/tool-use and CI repair strength |

### 2. Candidate-diversity ensemble

Multiple models independently produce:

- inferred spec
- architecture plan
- suspicious edge cases
- implementation strategy

A critic/router merges them into a canonical ProgramSpec IR.

Best used for probing, spec inference, and planning. It is especially valuable because ProgramBench failures often come from missed behavior.

### 3. Competitive implementation ensemble

Multiple candidate implementations are generated, then selected using behavioral tests against the executable oracle.

This is expensive but empirically grounded because the original binary can act as an oracle for visible/probed behavior.

## Preferred first architecture

Start with:

```text
multi-model behavioral reconstruction
        ↓
single canonical ProgramSpec IR
        ↓
single strong builder/repair agent
```

Do not ensemble final code first. Ensemble the spec first. A wrong spec makes even strong code generation useless.

## Spike plan

### Spike 001: Behavioral Probe Harness

Given a ProgramBench binary and docs, when the harness runs systematic probes, then it emits useful ProgramSpec IR.

Minimum probes:

- no args
- `--help`
- `-h`
- invalid args
- discovered subcommands
- mutated flags
- sample generated inputs
- stdout/stderr/exit code capture

### Spike 002: Spec-to-Implementation Agent

Given a manually cleaned ProgramSpec IR, when the builder runs, then it produces a compiling implementation that passes generated golden tests.

### Spike 003: Repair Loop

Given original binary and candidate implementation, when outputs diverge, then the system classifies the failure and routes back to the correct stage.

Failure classes:

- missing spec behavior
- incorrect architecture
- implementation bug
- build/runtime issue
- formatting mismatch
