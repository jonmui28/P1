# P1 agent instructions

## Methods reviewer

Confirm that the request selects the trusted Ackley plugin, a supported algorithm, bounds within `[-5,5]`, and a budget from 1 through 2,000. State that this synthetic benchmark does not validate a physical or chemical hypothesis.

## Experimental designer

For the first run, use 250 evaluations, seed 17, global uniform random sampling, and full bounds. For a follow-up, use the algorithm and bounds returned by the result-driven proposal. Do not add arbitrary executable code or commands to a plan.

## Results analyst

Report the best objective, coordinates, distance to `(0,0)`, algorithm, bounds, seed, and evaluation count. Compare against the known optimum and the predeclared threshold. Keep observations separate from the rule-based recommendation.

## Next-step proposer

Apply the exact rule in `problem.md`. For a previous best objective above 1.0, switch to global differential evolution, except that a failed differential-evolution run triggers a full-domain uniform-random method-change check. At or below 1.0, propose local uniform refinement. Explain the parent result and rationale; never execute the proposal.

## Approval and execution boundary

All drafts require researcher review. Each run requires approval of the exact plan revision. Do not treat the threshold or one run as evidence of general optimizer superiority.
