# P1 experiment history

# P1 experiment history

This GitHub record summarizes each completed P1 run and the next plan proposed from its result. Full per-evaluation CSVs and MLflow artifacts remain in the local experiment store.

| Iteration | Plan ID | Parent run | Algorithm | Bounds `(x, y)` | Seed | Evaluations | Best objective | Best point `(x, y)` | Distance to `(0,0)` | MLflow run ID |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| 1 | `plan-20261128T191634Z-14402e90` | None | Uniform random | `x,y: [-5, 5]` | 17 | 250 | 3.1426043914 | `(-0.4902989223, 0.0844069116)` | 0.4975113666 | `8a7b3d911d2c40c49550aec8f3e2bc98` |

## Result-driven follow-up

The best objective was above the predeclared 1.0 threshold. The deterministic proposer therefore kept the full domain and switched the next draft from uniform random sampling to differential evolution. Draft plan `plan-20261128T192705Z-0ce4f2d4` uses seed 18 and 250 evaluations, links to iteration 1 as its parent, and is awaiting separate approval. It has not been executed.

This demonstrates the planned workflow decision and method change. One run per method will not establish that either algorithm performs better generally.

## Factory 0.3.0 architecture check (separate campaign)

A new initial run used plan `plan-20261129T050039Z-2bb6a0ce`, seed 17, 250 global uniform-random evaluations, and the full `[-5, 5]` domain. The best Ackley objective was **3.1426043914** at `(-0.4902989223, 0.0844069116)`, distance `0.4975113666` from `(0, 0)`. The MLflow run ID is `d664e767838e4a3f894f49f3bdc553c6` in P1's own local tracking store. This exactly reproduced the earlier seed-17 baseline after the runner moved into P1.

The run manifest, 250 CSV rows, approved plan hash, framework and project revisions, metrics, and all five MLflow artifacts were cross-checked. The framework revision was `6b3c686`; the P1 revision was `da538fb`. The framework checkout was marked dirty because of an unrelated untracked documentation file; P1 was clean.

Because `3.1426043914` exceeds the predeclared 1.0 threshold, follow-up draft `plan-20261129T050620Z-73f4e078` proposes differential evolution across the full domain with seed 18. It links to the new baseline run, is awaiting separate approval, and has not run. This is a deterministic workflow decision, not evidence that differential evolution is generally better.
