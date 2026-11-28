# P1 experiment history

# P1 experiment history

This GitHub record summarizes each completed P1 run and the next plan proposed from its result. Full per-evaluation CSVs and MLflow artifacts remain in the local experiment store.

| Iteration | Plan ID | Parent run | Algorithm | Bounds `(x, y)` | Seed | Evaluations | Best objective | Best point `(x, y)` | Distance to `(0,0)` | MLflow run ID |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| 1 | `plan-20261128T191634Z-14402e90` | None | Uniform random | `x,y: [-5, 5]` | 17 | 250 | 3.1426043914 | `(-0.4902989223, 0.0844069116)` | 0.4975113666 | `8a7b3d911d2c40c49550aec8f3e2bc98` |

## Result-driven follow-up

The best objective was above the predeclared 1.0 threshold. The deterministic proposer therefore kept the full domain and switched the next draft from uniform random sampling to differential evolution. Draft plan `plan-20261128T192705Z-0ce4f2d4` uses seed 18 and 250 evaluations, links to iteration 1 as its parent, and is awaiting separate approval. It has not been executed.

This demonstrates the planned workflow decision and method change. One run per method will not establish that either algorithm performs better generally.
