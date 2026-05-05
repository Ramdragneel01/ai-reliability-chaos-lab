# AI Reliability Chaos Lab

Production-grade chaos platform for LLM and agent systems that injects deterministic failures, applies mitigation policies, and measures reliability recovery.

![CI](https://github.com/Ramdragneel01/ai-reliability-chaos-lab/actions/workflows/ci.yml/badge.svg)
![Release](https://github.com/Ramdragneel01/ai-reliability-chaos-lab/actions/workflows/release.yml/badge.svg)

## Why This Project Exists

Traditional AI demos stop at a happy-path response. This project is built to answer a harder question: how does an AI workflow behave under failure pressure, and how quickly can it recover with policy-driven mitigation.

## Visual Evidence

1. Architecture reference: `ARCHITECTURE.md`
2. Scenario and metrics docs: `docs/SCENARIOS.md`, `docs/METRICS.md`
3. Benchmark report artifact: `artifacts/benchmark_report.md` (generated via script)

## Results (Measured Numbers)

Current deterministic benchmark snapshot (policy averages from `scripts/run_benchmark.py`):

| Policy Mode | Average Reliability Delta | Highest Risk Scenario |
| --- | ---: | --- |
| strict | +0.3400 | tool-timeout |
| balanced | +0.2500 | tool-timeout |
| latency-first | +0.1500 | tool-timeout |

## Features

1. Deterministic chaos engine for repeatable reliability experiments.
2. Policy-driven mitigation modes: strict, balanced, latency-first.
3. Backend API for scenario execution and aggregate scorecards.
4. Frontend dashboard with controls, scorecard view, and incident timeline.
5. Security middleware: host checks, request-size guards, rate limiting, optional API key.
6. Docker Compose deployment for backend and frontend.
7. CI and semantic-tag release workflows.

## Chaos Scenarios Catalog

Implemented baseline scenarios:

1. retrieval-corruption
2. tool-timeout
3. prompt-injection
4. context-truncation

Planned expansion scenarios are listed in `docs/SCENARIOS.md`.

## Reliability Scorecard Model

Per run metrics:

1. faithfulness
2. latency_p95_ms
3. failure_rate
4. estimated_cost_usd

Composite signal:

`reliability_delta = (after_faithfulness - before_faithfulness) - (after_failure_rate - before_failure_rate)`

## Quick Start (Local)

Backend:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:

```bash
npm --prefix frontend install
npm --prefix frontend run dev
```

Open:

1. Frontend: `http://localhost:5173`
2. Backend health: `http://localhost:8000/health`

## API Usage Examples

List scenarios:

```bash
curl http://localhost:8000/scenarios
```

Run scenario:

```bash
curl -X POST http://localhost:8000/run \
	-H "Content-Type: application/json" \
	-d '{"scenario_id":"tool-timeout","policy_mode":"balanced","seed":42}'
```

Fetch scorecard:

```bash
curl "http://localhost:8000/scorecard?policy_mode=strict"
```

## Policy Mitigation Modes

1. strict: maximize reliability and safety under failure conditions.
2. balanced: preserve strong reliability with moderate latency impact.
3. latency-first: prioritize response time during partial outages.

## Architecture Snapshot

System design and runtime flow are documented in `ARCHITECTURE.md`.

## Testing and Validation Commands

```bash
# backend
ruff check backend/app backend/tests
pytest -q backend/tests

# frontend
npm --prefix frontend run test
npm --prefix frontend run build
```

## Benchmark Reproducibility Steps

```bash
python scripts/seed_scenarios.py
python scripts/run_benchmark.py
python scripts/export_report.py
```

Generated artifacts:

1. `artifacts/seeded_runs.json`
2. `artifacts/benchmark_scorecards.json`
3. `artifacts/benchmark_report.md`

## Security Baseline

1. Request-size limits prevent oversized payload abuse.
2. Rate limiting reduces burst contention and abuse risk.
3. Host allowlist blocks unexpected host headers.
4. Optional API key protects scenario execution endpoint.
5. CORS allowlist is runtime-configurable.

See `SECURITY.md` for reporting and policy details.

## Limitations

1. Current metrics are deterministic proxies, not live model telemetry.
2. Rate limiting is in-memory and should be replaced by distributed storage in multi-instance deployments.
3. Scenario set is expanding; only four baseline scenarios are currently implemented.

## Roadmap

1. Add ten full production scenarios with external dependency simulation.
2. Add persistent run history and trend dashboards.
3. Add SLO-aware gating for release decisions.
4. Add OpenTelemetry traces and incident correlation IDs.

## Documentation Index

1. `ARCHITECTURE.md`
2. `docs/API.md`
3. `docs/DEPLOYMENT.md`
4. `docs/TESTING.md`
5. `docs/SCENARIOS.md`
6. `docs/METRICS.md`
7. `docs/RUNBOOK.md`

## License and Contribution

1. License: `LICENSE`
2. Contribution Guide: `CONTRIBUTING.md`
3. Security Policy: `SECURITY.md`
4. Changelog: `CHANGELOG.md`
