from fastapi import FastAPI

from backend.app.models import HealthResponse, ScenarioListResponse
from backend.app.scenario_catalog import SCENARIO_CATALOG


app = FastAPI(title="AI Reliability Chaos Lab API", version="0.1.0")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse()


@app.get("/scenarios", response_model=ScenarioListResponse)
def list_scenarios() -> ScenarioListResponse:
    return ScenarioListResponse(count=len(SCENARIO_CATALOG), scenarios=SCENARIO_CATALOG)
