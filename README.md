# P1: adaptive Ackley benchmark

This independent research repository owns the P1 problem definition, protocol, agent guidance, request, trusted experiment plugin, and results history. Open `P1.code-workspace` in the neighboring `Agentic-Research-Workspace` folder to work on P1 beside the shared factory repository.

The plugin in `src/p1_problem/` implements `ackley-optimization` and a predeclared deterministic adaptation rule. The factory package provides generic planning, approval, execution, and MLflow tracking. This benchmark is a workflow test, not a model-backed scientific analysis.

Install both editable packages in the `agentic-research-factory` Conda environment. Then draft a plan:

```powershell
research-factory plan --request C:\Users\jonmu\Documents\Agentic-Research-Workspace\P1\requests\ackley_request.md --trials 250 --seed 17
```

The plan is saved in this repository's ignored `plans/` folder. Review it, then use `research-factory approve --plan <plan-path>` and `research-factory run --plan <plan-path>` when ready. Under this exact-plan path, each iteration requires fresh approval. P1 changes are tracked in [GitHub Issue #1](https://github.com/jonmui28/P1/issues/1).

Earlier plans and runs have been moved here as historical records; the earlier shared MLflow store is archived beside the project repositories in `legacy-mlflow/`. New runs use this project's own `mlflow/` store. Historical schema 1/2 plans must be redrafted with the installed plugin before any new execution.

## Draft pilot campaign charter

`campaigns/p1-method-comparison-pilot-v1.json` is a factory 0.4.0 charter for three matched 250-evaluation uniform-versus-differential-evolution pairs, with one optional matched 500-evaluation diagnostic pair. It allows at most eight local runs and 2,500 objective evaluations. It is a draft: storing it in Git does not approve or run it.

Review with `research-factory campaign validate --charter campaigns/p1-method-comparison-pilot-v1.json --project-dir .` and `research-factory campaign status --charter campaigns/p1-method-comparison-pilot-v1.json --project-dir .`. If you later approve the exact charter, `research-factory campaign run --charter campaigns/p1-method-comparison-pilot-v1.json --project-dir . --max-steps 1` executes at most one new step. See the factory's `docs/campaign_charters.md` for the approval and safety rules. This pilot uses a deterministic decision rule, not a model-backed analyst.
