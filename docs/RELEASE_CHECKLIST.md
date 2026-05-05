# Release Checklist

Use this checklist before creating `v*.*.*` tags.

## Quality Gates

1. `ruff check backend/app backend/tests`
2. `pytest -q backend/tests`
3. `npm --prefix frontend run test`
4. `npm --prefix frontend run build`

## Deployment Validation

1. `docker compose up --build`
2. Verify frontend loads and can run at least one scenario.
3. Verify scorecard endpoint and timeline updates.

## Security Validation

1. Confirm `API_KEY` and production host allowlist values are configured.
2. Confirm `CORS_ORIGINS` is restricted to deployed frontend domain.
3. Confirm no secrets are committed to the repository.

## Release Artifact Validation

1. Run benchmark scripts and refresh evidence artifacts.
2. Update `CHANGELOG.md` release notes.
3. Push semantic tag to trigger release workflow.
