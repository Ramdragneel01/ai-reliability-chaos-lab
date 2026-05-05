from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.app.config import get_settings
from backend.app.engine import POLICY_EFFECTS, SCENARIO_PROFILES, run_scenario
from backend.app.middleware import SecurityMiddleware
from backend.app.models import HealthResponse, PolicyListResponse, ScenarioListResponse
from backend.app.models import RunScenarioRequest, ScenarioRunResponse, ScorecardResponse
from backend.app.policies import POLICY_CATALOG
from backend.app.scenario_catalog import SCENARIO_CATALOG
from backend.app.scorecard import build_scorecard


app = FastAPI(title="AI Reliability Chaos Lab API", version="0.1.0")
settings = get_settings()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
app.add_middleware(SecurityMiddleware, settings=settings)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse()


@app.get("/scenarios", response_model=ScenarioListResponse)
def list_scenarios() -> ScenarioListResponse:
    return ScenarioListResponse(count=len(SCENARIO_CATALOG), scenarios=SCENARIO_CATALOG)


@app.get("/policies", response_model=PolicyListResponse)
def list_policies() -> PolicyListResponse:
    return PolicyListResponse(count=len(POLICY_CATALOG), policies=POLICY_CATALOG)


@app.post("/run", response_model=ScenarioRunResponse)
def run(request: RunScenarioRequest) -> ScenarioRunResponse:
    if request.scenario_id not in SCENARIO_PROFILES:
        raise HTTPException(status_code=404, detail=f"Unknown scenario_id: {request.scenario_id}")
    if request.policy_mode not in POLICY_EFFECTS:
        raise HTTPException(status_code=400, detail=f"Unknown policy_mode: {request.policy_mode}")
    return run_scenario(request.scenario_id, request.policy_mode, seed=request.seed)


@app.get("/scorecard", response_model=ScorecardResponse)
def scorecard(policy_mode: str = "balanced") -> ScorecardResponse:
    if policy_mode not in POLICY_EFFECTS:
        raise HTTPException(status_code=400, detail=f"Unknown policy_mode: {policy_mode}")
    return build_scorecard(policy_mode=policy_mode)
