# Testing Strategy

## Backend Tests

```bash
pytest -q backend/tests
```

Coverage includes:

1. Health and scenario endpoints.
2. Run endpoint success and error paths.
3. Scorecard endpoint behavior.
4. Deterministic metric bound checks.
5. Catalog/engine consistency guards (scenario IDs, severities, policy modes).
6. Engine mitigation invariants across every scenario x policy combination.

## Frontend Tests

```bash
npm --prefix frontend run test
```

Coverage includes:

1. Scorecard utility formatting and ranking.
2. API base configuration behavior.

## CI Validation

CI executes backend lint and tests, plus frontend test and build checks.
