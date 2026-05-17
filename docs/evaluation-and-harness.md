# Evaluation and harness

## Short answer

Use **mini-SWE-agent** as the baseline scaffold/execution substrate for ProgramBench runs, but keep ProgramBench's official evaluator untouched.

The project should focus on model-side strategy and orchestration, not harness hacks.

## Two separate layers

### 1. ProgramBench evaluator

ProgramBench evaluates a directory shaped like:

```text
my-agent-run/
├── abishekvashok__cmatrix.5c082c6/
│   └── submission.tar.gz
├── agourlay__zip-password-finder.704700d/
│   └── submission.tar.gz
└── ...
```

Run evaluation with:

```bash
uv run programbench eval /path/to/my-agent-run
```

Summarize with:

```bash
uv run programbench info /path/to/my-agent-run
```

The evaluator only cares that each task directory contains a valid `submission.tar.gz`.

### 2. Agent scaffold used for inference

The ProgramBench leaderboard reports results evaluated with **mini-SWE-agent**. The rationale given by ProgramBench is that mini-SWE-agent is:

- widely adopted as a baseline
- deliberately minimal
- more transparent than large changing agent frameworks
- useful for apples-to-apples model comparison

So `program-benchmaxxing` should treat mini-SWE-agent as the fixed executor while improving the policy/orchestration around it.

## Constraints

Important ProgramBench constraints:

- inference must run without internet access
- task images are Docker images tagged `task_cleanroom`
- Docker images are built for `linux/amd64`
- final submissions are complete codebases archived as `.tar.gz`
- evaluation uses separate task images tagged `task`
- test blobs can be downloaded on demand from Hugging Face during evaluation
- `programbench info` should be used for final scoring summaries

Example installation/eval flow:

```bash
git clone https://github.com/facebookresearch/ProgramBench.git
cd ProgramBench
uv sync

# optional: pre-download all test blobs
uv run programbench blob sync

# evaluate a run
uv run programbench eval /path/to/program-benchmaxxing/runs/my-agent-run

# summarize score
uv run programbench info /path/to/program-benchmaxxing/runs/my-agent-run
```

## What is off-limits

Avoid anything that looks like benchmark harness tuning:

- modifying ProgramBench evaluator logic
- exploiting hidden/known test details
- task-specific wrappers or special casing
- internet access during inference
- decompilation/source retrieval
- original source lookup
- custom per-task hacks

These would weaken the credibility of the result.

## What is allowed and valuable

Optimize model-side behavior:

- system prompts
- stage-specific prompts
- model routing
- multi-model spec ensemble
- tool-use policy inside the agent trajectory
- self-generated probe plans
- intermediate ProgramSpec IR
- reflection/repair loops
- output comparison discipline
- test generation from observed binary behavior
- candidate selection using the original executable as oracle
- trajectory-level planning before coding
- failure classification: spec miss vs build issue vs implementation bug

## Clean research framing

```text
mini-SWE-agent = constant executor
program-benchmaxxing = model-side policy/orchestration
ProgramBench evaluator = untouched judge
```

The strongest claim is:

> Under the standard mini-SWE-agent scaffold, benchmark-conditioned model routing and explicit behavioral-spec reconstruction improve ProgramBench performance.

## Recommended experiment ladder

| Variant | Purpose |
|---|---|
| Vanilla mini-SWE-agent | baseline |
| mini-SWE-agent + staged prompting | tests decomposition |
| multi-model spec ensemble | tests spec diversity |
| stage-specialist ensemble | tests benchmark-conditioned routing |
| full system | tests complete method |
| random model routing | controls whether specialist routing matters |

## Strict vs research mode

### Strict leaderboard-compatible mode

- mini-SWE-agent scaffold
- no internet during inference
- generic prompts and orchestration
- untouched ProgramBench evaluator
- valid `submission.tar.gz` per task

### Research/debug mode

- richer logs
- failure analysis
- optional internet outside inference for paper/model research
- trajectory comparison
- ablation runs
- prompt/system design iteration

Research mode is for development. Strict mode is for credible scores.
