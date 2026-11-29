"""P1 Ackley benchmark and its predeclared deterministic method rule."""

from __future__ import annotations

from math import isfinite
from pathlib import Path
from typing import Any

from .experiment import run as run_experiment


BOUNDS = {"x": [-5.0, 5.0], "y": [-5.0, 5.0]}
THRESHOLD = 1.0


def _valid_bounds(bounds: Any) -> bool:
    try:
        return all(
            BOUNDS[axis][0] <= float(bounds[axis][0]) < float(bounds[axis][1]) <= BOUNDS[axis][1]
            for axis in BOUNDS
        )
    except (KeyError, IndexError, TypeError, ValueError):
        return False


class P1Plugin:
    experiment_id = "ackley-optimization"
    scope_note = "This synthetic workflow demo does not test a real-world scientific hypothesis."
    max_evaluations = 2_000

    def review_methods(self, intake: dict[str, Any], trials: int) -> dict[str, Any]:
        method = intake["proposed_method"].lower()
        supported = any(
            phrase in method for phrase in (
                "random search", "uniform random", "uniform sampling",
                "randomly sample", "differential evolution",
            )
        )
        return {
            "status": "eligible" if supported else "needs_revision",
            "checks": {"supported_method": supported},
            "findings": (
                ["The request matches P1's bounded optimization plugin.",
                 "This workflow benchmark does not test a physical or chemical hypothesis."]
                if supported else ["P1 requires uniform sampling or differential evolution."]
            ),
        }

    def suggest_next_step(self, previous_run: dict[str, Any]) -> dict[str, Any]:
        metrics, parameters = previous_run.get("metrics", {}), previous_run.get("parameters", {})
        try:
            best = float(metrics["best_objective"])
            center = {axis: float(metrics[f"best_{axis}"]) for axis in BOUNDS}
            if not isfinite(best) or not all(isfinite(value) for value in center.values()):
                raise ValueError("Non-finite best point.")
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError("Previous P1 run lacks finite best-point metrics.") from error

        previous_algorithm = parameters.get("algorithm", "uniform_random")
        if best > THRESHOLD:
            if previous_algorithm != "differential_evolution":
                algorithm = "differential_evolution"
                rationale = (
                    f"The previous best Ackley objective ({best:.6g}) exceeds the predeclared "
                    "1.0 threshold. Keep the full domain and switch to differential evolution "
                    "to test a population-based search."
                )
            else:
                algorithm = "uniform_random"
                rationale = (
                    f"Differential evolution still produced {best:.6g}, above the predeclared "
                    "1.0 threshold. Use a fresh global uniform sample as a method-change check."
                )
            bounds = {axis: list(interval) for axis, interval in BOUNDS.items()}
        else:
            algorithm = "uniform_random"
            previous_bounds = parameters.get("search_bounds", BOUNDS)
            if not _valid_bounds(previous_bounds):
                raise ValueError("Previous P1 search bounds are malformed.")
            bounds = {}
            for axis, (global_low, global_high) in BOUNDS.items():
                low, high = (float(value) for value in previous_bounds[axis])
                radius = max((high - low) / 4.0, 0.05)
                bounds[axis] = [
                    round(max(global_low, center[axis] - radius), 12),
                    round(min(global_high, center[axis] + radius), 12),
                ]
            if not _valid_bounds(bounds):
                raise ValueError("Previous best point produced an empty P1 follow-up region.")
            rationale = (
                f"The previous best Ackley objective ({best:.6g}) met the predeclared 1.0 "
                "threshold. Refine locally around the best observed point."
            )
        method = (
            "Differential evolution across the full bounded domain."
            if algorithm == "differential_evolution"
            else "Uniform random search within the proposed bounds."
        )
        return {
            "agent": "next_step_proposer", "status": "complete",
            "strategy": "ackley_result_threshold_adaptation", "algorithm": algorithm,
            "method": method, "search_bounds": bounds, "rationale": rationale,
            "based_on_run_id": previous_run["run_id"],
        }

    def design_protocol(
        self, intake: dict[str, Any], methods_review: dict[str, Any],
        trials: int, seed: int, suggestion: dict[str, Any] | None,
    ) -> dict[str, Any]:
        algorithm = suggestion["algorithm"] if suggestion else "uniform_random"
        return {
            "experiment_id": self.experiment_id,
            "objective": "Ackley(x, y), global minimum 0 at (0, 0)",
            "known_optimum": {"x": 0.0, "y": 0.0, "value": 0.0},
            "algorithm": algorithm,
            "method": suggestion["method"] if suggestion else
                "Uniform random search over the full Ackley domain [-5, 5] for x and y.",
            "search_bounds": suggestion["search_bounds"] if suggestion else BOUNDS,
            "trials": trials, "seed": seed,
            "adaptation_threshold": THRESHOLD,
            "metrics": ["best_objective", "best_x", "best_y", "distance_to_optimum",
                        "evaluations", "runtime_seconds"],
            "expected_outputs": ["results.csv", "manifest.json", "report.md", "plan.json"],
            "resource_limits": {"max_evaluations": self.max_evaluations, "network_access": False},
            "request_hypothesis": intake["hypothesis"],
            "request_method": intake["proposed_method"],
            "methods_review_status": methods_review["status"],
        }

    def protocol_checks(
        self, intake: dict[str, Any], methods_review: dict[str, Any],
        protocol: dict[str, Any], suggestion: dict[str, Any] | None,
    ) -> dict[str, bool]:
        algorithm = protocol.get("algorithm")
        return {
            "search_bounds_bounded": _valid_bounds(protocol.get("search_bounds")),
            "supported_algorithm": algorithm in {"uniform_random", "differential_evolution"},
            "algorithm_budget_valid": algorithm != "differential_evolution" or protocol["trials"] >= 4,
            "adaptation_threshold_fixed": protocol.get("adaptation_threshold") == THRESHOLD,
            "resource_limit_fixed": protocol.get("resource_limits") == {
                "max_evaluations": self.max_evaluations, "network_access": False
            },
        }

    def run(self, protocol: dict[str, Any], output_dir: Path) -> dict[str, float]:
        return run_experiment(
            trials=int(protocol["trials"]), seed=int(protocol["seed"]),
            output_dir=output_dir, search_bounds=protocol["search_bounds"],
            algorithm=str(protocol["algorithm"]),
        )

    def analyze_results(self, metrics: dict[str, float], plan: dict[str, Any]) -> str:
        protocol = plan["protocol"]
        outcome = (
            "The predeclared threshold was met; the follow-up rule will draft a local uniform refinement."
            if metrics["best_objective"] <= THRESHOLD
            else "The predeclared threshold was not met; the follow-up rule will change the method while keeping the search global."
        )
        return (
            "## Observations\n\n"
            f"The Ackley benchmark used {protocol['algorithm']} for {int(metrics['evaluations'])} "
            f"evaluations with seed {int(protocol['seed'])} inside {protocol['search_bounds']}. "
            f"The best objective was {metrics['best_objective']:.8g} at "
            f"(x={metrics['best_x']:.6g}, y={metrics['best_y']:.6g}), at distance "
            f"{metrics['distance_to_optimum']:.6g} from the known optimum (0, 0).\n\n"
            "## Interpretation and next-step rule\n\n"
            f"{outcome} This is a deterministic workflow decision, not a model-backed scientific "
            "judgment. Compare runs and seeds before claiming one search method is generally better.\n"
        )


PLUGIN = P1Plugin()
