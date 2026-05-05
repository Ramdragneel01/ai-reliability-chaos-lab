# Architecture

AI Reliability Chaos Lab is composed of two deployable services:

1. Backend API (`FastAPI`): deterministic scenario execution, policy simulation, scorecard generation.
2. Frontend UI (`React + Vite + Nginx`): run controls, scorecard view, incident timeline view.

## High-Level Flow

1. User selects a scenario and policy mode.
2. Frontend posts run request to backend (`POST /run`).
3. Backend injects scenario profile, computes degraded metrics, applies mitigation policy.
4. Backend returns before and after metrics plus timeline events.
5. Frontend refreshes policy scorecard from `GET /scorecard`.

## Reliability Data Model

Each run carries:

1. Before metrics (faithfulness, latency, failure rate, cost).
2. After metrics (post-policy mitigation).
3. Reliability delta (composite improvement score).
4. Timeline events (inject, observe, mitigate, verify).

## Security Controls

1. Host allowlist validation.
2. Request size limits.
3. In-memory rate limiting.
4. Optional API key enforcement for run endpoint.
5. CORS allowlist from runtime config.
