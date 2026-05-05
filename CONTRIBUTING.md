# Contributing

## Development Flow

1. Create a branch from `main`.
2. Keep each pull request focused on one concern.
3. Run local checks before opening a pull request.

## Required Local Checks

1. Backend tests: `pytest -q`
2. Frontend tests: `npm --prefix frontend test`
3. Frontend build: `npm --prefix frontend run build`

## Pull Request Checklist

1. Include a clear summary and why the change is needed.
2. Add or update tests for behavior changes.
3. Update docs when API, config, or architecture changes.
4. Keep backward compatibility notes in `CHANGELOG.md`.
