# Runbook

## Incident Triage Flow

1. Confirm impacted scenario or endpoint.
2. Inspect last run timeline and scorecard deltas.
3. Switch to `strict` policy for containment.
4. Re-run scenario and compare before or after metrics.
5. Document mitigation and follow-up actions.

## Pre-Release Checks

1. `pytest -q backend/tests`
2. `npm --prefix frontend run test`
3. `npm --prefix frontend run build`
4. `docker compose up --build`

## Rollback Guidance

1. Revert to previous stable tag.
2. Disable affected scenario if regression is isolated.
3. Keep strict policy mode active until validation passes.
