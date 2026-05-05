import type { PolicyMode, ScenarioDefinition, ScenarioRunResponse, ScorecardResponse } from "./types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "/api";

export function getApiBase(): string {
    return API_BASE;
}

async function http<T>(path: string, init?: RequestInit): Promise<T> {
    const response = await fetch(`${API_BASE}${path}`, {
        headers: {
            "Content-Type": "application/json",
            ...(init?.headers ?? {})
        },
        ...init
    });

    if (!response.ok) {
        const text = await response.text();
        throw new Error(`API ${response.status}: ${text}`);
    }

    return response.json() as Promise<T>;
}

export async function fetchScenarios(): Promise<ScenarioDefinition[]> {
    const payload = await http<{ scenarios: ScenarioDefinition[] }>("/scenarios");
    return payload.scenarios;
}

export async function fetchScorecard(policyMode: PolicyMode): Promise<ScorecardResponse> {
    return http<ScorecardResponse>(`/scorecard?policy_mode=${policyMode}`);
}

export async function runScenario(scenarioId: string, policyMode: PolicyMode): Promise<ScenarioRunResponse> {
    return http<ScenarioRunResponse>("/run", {
        method: "POST",
        body: JSON.stringify({ scenario_id: scenarioId, policy_mode: policyMode, seed: 42 })
    });
}
