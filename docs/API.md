# API Reference

Base URL (local): `http://localhost:8000`

## GET /health

Returns service health metadata.

## GET /scenarios

Returns deterministic scenario catalog with IDs and severity defaults.

## GET /policies

Returns policy mode definitions and tradeoffs.

## POST /run

Request body:

```json
{
  "scenario_id": "tool-timeout",
  "policy_mode": "balanced",
  "seed": 42
}
```

Response contains before and after metrics, reliability delta, and timeline events.

## GET /scorecard?policy_mode=balanced

Returns aggregate reliability signals across all supported scenarios for a selected policy mode.
