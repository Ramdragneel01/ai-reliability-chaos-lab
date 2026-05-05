from fastapi import FastAPI, HTTPException

from backend.app.engine import SCENARIO_PROFILES, run_scenario
from backend.app.models import HealthResponse, ScenarioListResponse
from backend.app.models import RunScenarioRequest, ScenarioRunResponse
from backend.app.scenario_catalog import SCENARIO_CATALOG


app = FastAPI(title="AI Reliability Chaos Lab API", version="0.1.0")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse()


@app.get("/scenarios", response_model=ScenarioListResponse)
def list_scenarios() -> ScenarioListResponse:
    return ScenarioListResponse(count=len(SCENARIO_CATALOG), scenarios=SCENARIO_CATALOG)


@app.post("/run", response_model=ScenarioRunResponse)
def run(request: RunScenarioRequest) -> ScenarioRunResponse:
    if request.scenario_id not in SCENARIO_PROFILES:
        raise HTTPException(status_code=404, detail=f"Unknown scenario_id: {request.scenario_id}")
    return run_scenario(request.scenario_id, request.policy_mode)
