# Metrics Model

## Primary Metrics

1. `faithfulness`: grounded-answer quality score.
2. `latency_p95_ms`: p95 response latency.
3. `failure_rate`: request failure ratio.
4. `estimated_cost_usd`: proxy cost per request.

## Composite Signal

`reliability_delta = (after_faithfulness - before_faithfulness) - (after_failure_rate - before_failure_rate)`

Higher values indicate stronger mitigation impact.

## Scorecard Interpretation

1. Positive average delta: policy improves reliability overall.
2. High-risk scenario: scenario with highest pre-mitigation failure rate.
3. Best mitigation scenario: scenario with largest failure-rate drop.
