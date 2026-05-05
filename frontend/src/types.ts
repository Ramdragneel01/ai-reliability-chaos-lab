export type PolicyMode = "strict" | "balanced" | "latency-first";

export interface ScenarioDefinition {
    scenario_id: string;
    name: string;
    category: string;
    description: string;
    default_severity: "low" | "medium" | "high";
}

export interface ReliabilityMetrics {
    faithfulness: number;
    latency_p95_ms: number;
    failure_rate: number;
    estimated_cost_usd: number;
}

export interface TimelineEvent {
    step: number;
    phase: string;
    message: string;
}

export interface ScenarioRunResponse {
    run_id: string;
    scenario_id: string;
    policy_mode: PolicyMode;
    severity: string;
    before: ReliabilityMetrics;
    after: ReliabilityMetrics;
    reliability_delta: number;
    events: TimelineEvent[];
    timestamp: string;
}

export interface ScorecardScenarioEntry {
    scenario_id: string;
    reliability_delta: number;
    before_failure_rate: number;
    after_failure_rate: number;
}

export interface ScorecardResponse {
    policy_mode: PolicyMode;
    average_reliability_delta: number;
    highest_risk_scenario: string;
    scenarios: ScorecardScenarioEntry[];
}
