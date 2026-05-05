from backend.app.engine import SCENARIO_PROFILES, run_scenario
from backend.app.scorecard import build_scorecard


def test_scorecard_contains_all_scenarios() -> None:
    scorecard = build_scorecard("balanced")
    assert scorecard.policy_mode == "balanced"
    assert len(scorecard.scenarios) == len(SCENARIO_PROFILES)


def test_scorecard_average_matches_entry_mean() -> None:
    scorecard = build_scorecard("strict")
    calculated = round(
        sum(item.reliability_delta for item in scorecard.scenarios) / len(scorecard.scenarios),
        4,
    )
    assert scorecard.average_reliability_delta == calculated


def test_scorecard_highest_risk_uses_pre_mitigation_failure_rate() -> None:
    scorecard = build_scorecard("latency-first")
    expected = max(
        (run_scenario(scenario_id, "latency-first") for scenario_id in SCENARIO_PROFILES),
        key=lambda result: result.before.failure_rate,
    )
    assert scorecard.highest_risk_scenario == expected.scenario_id
