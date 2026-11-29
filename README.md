# P1: adaptive Ackley benchmark

This independent research repository owns the P1 problem definition, protocol, agent guidance, request, trusted experiment plugin, and results history. Open `P1.code-workspace` in the neighboring `Agentic-Research-Workspace` folder to work on P1 beside the shared factory repository.

The plugin in `src/p1_problem/` implements `ackley-optimization` and a predeclared deterministic adaptation rule. The factory package provides generic planning, approval, execution, and MLflow tracking. This benchmark is a workflow test, not a model-backed scientific analysis.

Install both editable packages in the `agentic-research-factory` Conda environment. Then draft a plan:

```powershell
research-factory plan --request C:\Users\jonmu\Documents\Agentic-Research-Workspace\P1\requests\ackley_request.md --trials 250 --seed 17
```

The plan is saved in this repository's ignored `plans/` folder. Review it, then use `research-factory approve --plan <plan-path>` and `research-factory run --plan <plan-path>` when ready. Each iteration requires fresh approval. P1 changes are tracked in [GitHub Issue #1](https://github.com/jonmui28/P1/issues/1).

Earlier plans and runs have been moved here as historical records; the earlier shared MLflow store is archived beside the project repositories in `legacy-mlflow/`. New runs use this project's own `mlflow/` store. Historical schema 1/2 plans must be redrafted with the installed plugin before any new execution.
