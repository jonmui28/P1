# Research request

Experiment: ackley-optimization

## Hypothesis

A global uniform-random baseline may not locate a sufficiently good point on the multimodal Ackley objective within 250 evaluations. If its best objective is above 1.0, a population-based global search is a reasonable methodology change to evaluate; if the result is 1.0 or below, local refinement is appropriate to test the incumbent basin.

## Proposed method

Start with a reproducible global uniform-random baseline over x and y in [-5, 5], using 250 evaluations and a fixed seed. After reviewing the result, use the predeclared 1.0 threshold to draft one follow-up: switch to differential evolution over the full domain when the objective is above 1.0, or propose narrower uniform-random refinement when it is at or below 1.0. If differential evolution remains above 1.0, propose a fresh global uniform-random run.

## Constraints

Run locally against the built-in synthetic Ackley function. Use no external data, services, equipment, or network access. Keep each run at or below 2,000 objective evaluations. Require a separate explicit approval for every run.
