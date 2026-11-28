# P1 problem definition

## Purpose

Test the local research workflow on a harder synthetic optimization landscape where a result can justify changing the next experiment's method. P1 checks bounded execution, result analysis, recorded decision logic, method changes across iterations, and run lineage. It does not represent a physical or chemical system.

## Objective

Minimize the two-dimensional Ackley function

```text
f(x, y) = -20 exp(-0.2 sqrt(0.5 (x^2 + y^2)))
          - exp(0.5 (cos(2 pi x) + cos(2 pi y)))
          + e + 20
```

over `x,y ∈ [-5,5]`. The known global minimum is `f(0,0) = 0`. The function has a broad multimodal landscape with many local minima, so local refinement around a poor incumbent can be premature.

## Hypothesis

A global uniform-random baseline may leave a best objective above 1.0. When that occurs, switching to a population-based global method is a reasonable next method to evaluate; when the baseline reaches 1.0 or lower, a local refinement can test whether its basin can be improved.

This is a hypothesis about a synthetic benchmark and a workflow decision rule, not a claim about an external scientific domain.

## Fixed baseline

- Algorithm: independent uniform random sampling.
- Domain: `x,y ∈ [-5,5]`.
- Evaluation budget: 250.
- Seed: 17 for the first plan.
- Metrics: best objective and coordinates, distance from the known optimum, evaluations, and runtime.
- Constraints: local execution only, no external data/network access, at most 2,000 evaluations per run.

## Predeclared follow-up rule

Let `best_objective` be the result of the immediately preceding run:

1. If `best_objective > 1.0`, retain the full domain and switch to differential evolution.
2. If `best_objective <= 1.0`, propose uniform-random local refinement around the best observed point, narrowing each previous interval to half its width.
3. If differential evolution still returns a value above 1.0, propose a fresh full-domain uniform-random run as a method-change check.

Each follow-up must be reviewed and explicitly approved as a new plan. The current implementation uses deterministic rules. It does not use an LLM to interpret evidence, and it does not claim that any method is superior from one stochastic run.

## Success criteria

- The plan names the objective, known optimum, bounds, seed, budget, algorithm, outputs, and limits.
- An unapproved or modified plan cannot execute.
- The run is recorded consistently in local artifacts and MLflow.
- A follow-up plan records its parent and applies the predeclared threshold to choose a different algorithm or narrower region.
- Reports distinguish observed metrics from the deterministic follow-up decision and avoid general claims about optimizer quality.
