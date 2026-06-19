import itertools

from backend.app.engine import POLICY_EFFECTS, SCENARIO_PROFILES, run_scenario

ALL_COMBINATIONS = list(itertools.product(SCENARIO_PROFILES, POLICY_EFFECTS))


def test_all_combinations_keep_metrics_within_bounds() -> None:
    for scenario_id, policy_mode in ALL_COMBINATIONS:
        result = run_scenario(scenario_id, policy_mode)
        for metrics in (result.before, result.after):
            assert 0.0 <= metrics.faithfulness <= 1.0
            assert 0.0 <= metrics.failure_rate <= 1.0
            assert metrics.latency_p95_ms >= 1.0
            assert metrics.estimated_cost_usd >= 0.0


def test_reliability_delta_is_bounded_for_all_combinations() -> None:
    for scenario_id, policy_mode in ALL_COMBINATIONS:
        result = run_scenario(scenario_id, policy_mode)
        assert -1.0 <= result.reliability_delta <= 1.0


def test_mitigation_never_reduces_faithfulness() -> None:
    for scenario_id, policy_mode in ALL_COMBINATIONS:
        result = run_scenario(scenario_id, policy_mode)
        assert result.after.faithfulness >= result.before.faithfulness, (
            f"{scenario_id}/{policy_mode} reduced faithfulness after mitigation"
        )


def test_mitigation_never_increases_failure_rate() -> None:
    for scenario_id, policy_mode in ALL_COMBINATIONS:
        result = run_scenario(scenario_id, policy_mode)
        assert result.after.failure_rate <= result.before.failure_rate, (
            f"{scenario_id}/{policy_mode} increased failure rate after mitigation"
        )


def test_run_id_is_unique_across_runs() -> None:
    run_ids = {run_scenario("tool-timeout", "balanced").run_id for _ in range(25)}
    assert len(run_ids) == 25
