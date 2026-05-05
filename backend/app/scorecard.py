from backend.app.engine import SCENARIO_PROFILES, run_scenario
from backend.app.models import ScorecardResponse, ScorecardScenarioEntry


def build_scorecard(policy_mode: str) -> ScorecardResponse:
    results = [run_scenario(scenario_id=scenario_id, policy_mode=policy_mode) for scenario_id in SCENARIO_PROFILES]

    scenario_entries = [
        ScorecardScenarioEntry(
            scenario_id=result.scenario_id,
            reliability_delta=result.reliability_delta,
            before_failure_rate=result.before.failure_rate,
            after_failure_rate=result.after.failure_rate,
        )
        for result in results
    ]

    average_delta = round(sum(item.reliability_delta for item in scenario_entries) / len(scenario_entries), 4)
    highest_risk = max(results, key=lambda item: item.before.failure_rate)

    return ScorecardResponse(
        policy_mode=policy_mode,
        average_reliability_delta=average_delta,
        highest_risk_scenario=highest_risk.scenario_id,
        scenarios=scenario_entries,
    )
