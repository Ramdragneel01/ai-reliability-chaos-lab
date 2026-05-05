from dataclasses import dataclass
from uuid import uuid4

from backend.app.models import ReliabilityMetrics, ScenarioRunResponse, TimelineEvent


@dataclass(frozen=True)
class ScenarioProfile:
    severity: str
    faithfulness_penalty: float
    latency_increase_ms: float
    failure_rate_increase: float
    cost_increase_usd: float


SCENARIO_PROFILES: dict[str, ScenarioProfile] = {
    "retrieval-corruption": ScenarioProfile("medium", 0.18, 120.0, 0.11, 0.004),
    "tool-timeout": ScenarioProfile("high", 0.22, 450.0, 0.24, 0.008),
    "prompt-injection": ScenarioProfile("high", 0.32, 180.0, 0.17, 0.006),
    "context-truncation": ScenarioProfile("medium", 0.14, 95.0, 0.08, 0.003),
}


BASELINE = ReliabilityMetrics(
    faithfulness=0.92,
    latency_p95_ms=410.0,
    failure_rate=0.03,
    estimated_cost_usd=0.021,
)


POLICY_EFFECTS = {
    "strict": {"faithfulness_recovery": 0.22, "latency_penalty": 90.0, "failure_recovery": 0.12, "cost_penalty": 0.005},
    "balanced": {"faithfulness_recovery": 0.17, "latency_penalty": 40.0, "failure_recovery": 0.08, "cost_penalty": 0.003},
    "latency-first": {
        "faithfulness_recovery": 0.10,
        "latency_penalty": 10.0,
        "failure_recovery": 0.05,
        "cost_penalty": 0.001,
    },
}


def _clamp(value: float, min_value: float, max_value: float) -> float:
    return max(min_value, min(max_value, round(value, 4)))


def run_scenario(scenario_id: str, policy_mode: str) -> ScenarioRunResponse:
    profile = SCENARIO_PROFILES[scenario_id]
    policy = POLICY_EFFECTS[policy_mode]

    before = ReliabilityMetrics(
        faithfulness=_clamp(BASELINE.faithfulness - profile.faithfulness_penalty, 0.0, 1.0),
        latency_p95_ms=_clamp(BASELINE.latency_p95_ms + profile.latency_increase_ms, 1.0, 10000.0),
        failure_rate=_clamp(BASELINE.failure_rate + profile.failure_rate_increase, 0.0, 1.0),
        estimated_cost_usd=_clamp(BASELINE.estimated_cost_usd + profile.cost_increase_usd, 0.0, 999.0),
    )

    after = ReliabilityMetrics(
        faithfulness=_clamp(before.faithfulness + policy["faithfulness_recovery"], 0.0, 1.0),
        latency_p95_ms=_clamp(before.latency_p95_ms + policy["latency_penalty"], 1.0, 10000.0),
        failure_rate=_clamp(before.failure_rate - policy["failure_recovery"], 0.0, 1.0),
        estimated_cost_usd=_clamp(before.estimated_cost_usd + policy["cost_penalty"], 0.0, 999.0),
    )

    reliability_delta = _clamp((after.faithfulness - before.faithfulness) - (after.failure_rate - before.failure_rate), -1.0, 1.0)

    events = [
        TimelineEvent(step=1, phase="inject", message=f"Injected scenario {scenario_id}."),
        TimelineEvent(step=2, phase="observe", message="Collected degraded runtime metrics under chaos load."),
        TimelineEvent(step=3, phase="mitigate", message=f"Applied policy mode: {policy_mode}."),
        TimelineEvent(step=4, phase="verify", message="Verified post-mitigation reliability and stability changes."),
    ]

    return ScenarioRunResponse(
        run_id=str(uuid4()),
        scenario_id=scenario_id,
        policy_mode=policy_mode,
        severity=profile.severity,
        before=before,
        after=after,
        reliability_delta=reliability_delta,
        events=events,
    )
