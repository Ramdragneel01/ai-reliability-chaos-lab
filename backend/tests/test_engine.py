from backend.app.engine import SCENARIO_PROFILES, run_scenario


def test_run_scenario_returns_expected_shape() -> None:
    result = run_scenario("retrieval-corruption", "balanced")
    assert result.scenario_id == "retrieval-corruption"
    assert result.policy_mode == "balanced"
    assert result.severity in {"medium", "high"}
    assert len(result.events) == 4


def test_run_scenario_keeps_metrics_bounded() -> None:
    for scenario_id in SCENARIO_PROFILES:
        result = run_scenario(scenario_id, "strict")
        assert 0.0 <= result.before.faithfulness <= 1.0
        assert 0.0 <= result.after.faithfulness <= 1.0
        assert 0.0 <= result.before.failure_rate <= 1.0
        assert 0.0 <= result.after.failure_rate <= 1.0


def test_run_scenario_is_reproducible_for_same_seed() -> None:
    first = run_scenario("tool-timeout", "balanced", seed=101)
    second = run_scenario("tool-timeout", "balanced", seed=101)

    assert first.before == second.before
    assert first.after == second.after
    assert first.reliability_delta == second.reliability_delta


def test_run_scenario_changes_with_different_seed() -> None:
    first = run_scenario("tool-timeout", "balanced", seed=101)
    second = run_scenario("tool-timeout", "balanced", seed=202)

    assert first.before != second.before
