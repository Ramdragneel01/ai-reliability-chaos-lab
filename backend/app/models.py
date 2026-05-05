from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    service: str = "ai-reliability-chaos-lab-api"
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class ScenarioDefinition(BaseModel):
    scenario_id: str
    name: str
    category: str
    description: str
    default_severity: Literal["low", "medium", "high"]


class ScenarioListResponse(BaseModel):
    count: int
    scenarios: list[ScenarioDefinition]


class RunScenarioRequest(BaseModel):
    scenario_id: str
    policy_mode: Literal["strict", "balanced", "latency-first"] = "balanced"
    seed: int = 42


class ReliabilityMetrics(BaseModel):
    faithfulness: float
    latency_p95_ms: float
    failure_rate: float
    estimated_cost_usd: float


class TimelineEvent(BaseModel):
    step: int
    phase: str
    message: str


class ScenarioRunResponse(BaseModel):
    run_id: str
    scenario_id: str
    policy_mode: str
    severity: str
    before: ReliabilityMetrics
    after: ReliabilityMetrics
    reliability_delta: float
    events: list[TimelineEvent]
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class PolicyDefinition(BaseModel):
    mode: Literal["strict", "balanced", "latency-first"]
    goal: str
    tradeoffs: str


class PolicyListResponse(BaseModel):
    count: int
    policies: list[PolicyDefinition]


class ScorecardScenarioEntry(BaseModel):
    scenario_id: str
    reliability_delta: float
    before_failure_rate: float
    after_failure_rate: float


class ScorecardResponse(BaseModel):
    policy_mode: str
    average_reliability_delta: float
    highest_risk_scenario: str
    scenarios: list[ScorecardScenarioEntry]
