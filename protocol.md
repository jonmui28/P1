# P1 protocol

## Iteration 1: global baseline

Draft `ackley-optimization` with 250 evaluations, seed 17, uniform random sampling, and full bounds `[-5,5]` on both axes. The plan is review-only until the user explicitly approves its exact plan ID.

## Results review

Use the best observed objective and its distance from `(0,0)` as the primary outcome. Preserve the raw `results.csv`, plan, approval record, report, and manifest in the local run directory; log the plan, parameters, metrics, and artifacts to MLflow.

## Follow-up adaptation

For a plan created with `--from-run`, the deterministic proposer applies the rule in `problem.md`:

- Above 1.0: differential evolution over the full domain. It uses a seeded population, bounded mutation with reflected boundary handling, and greedy candidate replacement.
- At or below 1.0: uniform random refinement centered on the best observed point within narrowed bounds.
- If differential evolution remains above 1.0: return to a fresh full-domain uniform-random sample and record that method change.

The agent's role is to apply this policy, attach the evidence and rationale, and prepare a plan for researcher review. The numerical optimization is performed only by the trusted Python plugin. Every follow-up requires new explicit approval.

## Interpretation limits

One run per method cannot establish a reliable performance ranking. Compare repeated seeds and, where useful, a fixed uniform-random baseline before describing expected optimizer performance. A successful workflow decision demonstrates the adaptation plumbing, not autonomous discovery or scientific validation.
