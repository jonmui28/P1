# P1 — Adaptive Ackley optimization benchmark

P1 is the second independently versioned problem repository. It extends the P0 workflow check from a convex objective to a multimodal landscape, then uses a predeclared result rule to choose a materially different follow-up method.

## Problem files

- [`problem.md`](problem.md) defines the Ackley objective, domain, hypothesis, and decision rule.
- [`protocol.md`](protocol.md) describes the baseline and how results determine the next method.
- [`requests/ackley_request.md`](requests/ackley_request.md) is the canonical request for drafting a plan.
- [`agent_instructions.md`](agent_instructions.md) records P1-specific review and adaptation behavior.
- [`experiment_history.md`](experiment_history.md) is the result log; it is intentionally empty until an approved experiment runs.

## Baseline plan

The first run is a 250-evaluation global uniform-random search with seed 17 over `x,y ∈ [-5,5]`. The problem tests whether the workflow records a result and then drafts a follow-up that responds to it:

- If the best objective is greater than 1.0, keep the full domain and switch to differential evolution.
- If it is 1.0 or less, use uniform sampling in a narrower region around the best point.

The 1.0 threshold is a predeclared workflow decision boundary, not a statistical guarantee or a claim that either method is generally superior. The current agents implement this rule deterministically; no model-backed researcher is configured.

## Prepare the draft plan

From the factory repository root:

```powershell
research-factory plan --request problems/P1/requests/ackley_request.md --trials 250 --seed 17
```

Review the saved plan and the method in its protocol. The CLI requires explicit approval of that exact plan before execution. Creating this repository and draft setup does not execute it.

The shared orchestration and trusted P1 runner live in the factory repository at `src/research_factory/`. The P1 repository owns the benchmark definition, request, protocol, agent instructions, and human-readable experiment history.

Track the P1 run and subsequent methodology changes in [GitHub Issue #1](https://github.com/jonmui28/P1/issues/1).
