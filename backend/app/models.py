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
