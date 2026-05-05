import { useEffect, useMemo, useState } from "react";

import { fetchScenarios, fetchScorecard, runScenario } from "./api";
import { formatDelta, highestFailureReduction } from "./scorecard";
import type { PolicyMode, ScenarioDefinition, ScenarioRunResponse, ScorecardResponse } from "./types";

const policyModes: PolicyMode[] = ["strict", "balanced", "latency-first"];

export function App() {
    const [scenarios, setScenarios] = useState<ScenarioDefinition[]>([]);
    const [selectedScenario, setSelectedScenario] = useState<string>("");
    const [policyMode, setPolicyMode] = useState<PolicyMode>("balanced");
    const [scorecard, setScorecard] = useState<ScorecardResponse | null>(null);
    const [runResult, setRunResult] = useState<ScenarioRunResponse | null>(null);
    const [isLoading, setIsLoading] = useState<boolean>(false);
    const [error, setError] = useState<string>("");

    useEffect(() => {
        async function loadData() {
            try {
                const [loadedScenarios, loadedScorecard] = await Promise.all([
                    fetchScenarios(),
                    fetchScorecard(policyMode)
                ]);
                setScenarios(loadedScenarios);
                setSelectedScenario((previous) => previous || loadedScenarios[0]?.scenario_id || "");
                setScorecard(loadedScorecard);
            } catch (loadError) {
                setError((loadError as Error).message);
            }
        }
        void loadData();
    }, []);

    useEffect(() => {
        async function refreshScorecard() {
            try {
                const loadedScorecard = await fetchScorecard(policyMode);
                setScorecard(loadedScorecard);
            } catch (loadError) {
                setError((loadError as Error).message);
            }
        }
        void refreshScorecard();
    }, [policyMode]);

    const selectedScenarioLabel = useMemo(() => {
        return scenarios.find((scenario) => scenario.scenario_id === selectedScenario)?.name ?? "-";
    }, [scenarios, selectedScenario]);

    const bestMitigationScenario = useMemo(() => {
        return highestFailureReduction(scorecard?.scenarios ?? []);
    }, [scorecard]);

    async function handleRun() {
        if (!selectedScenario) {
            return;
        }

        setIsLoading(true);
        setError("");
        try {
            const result = await runScenario(selectedScenario, policyMode);
            setRunResult(result);
            const updatedScorecard = await fetchScorecard(policyMode);
            setScorecard(updatedScorecard);
        } catch (runError) {
            setError((runError as Error).message);
        } finally {
            setIsLoading(false);
        }
    }

    return (
        <div className="app-shell">
            <header className="hero">
                <p className="eyebrow">Production Reliability</p>
                <h1>AI Reliability Chaos Lab</h1>
                <p className="subtitle">Run deterministic LLM failure scenarios and measure mitigation impact.</p>
            </header>

            <section className="panel">
                <h2>Chaos Execution</h2>
                <div className="control-grid">
                    <label>
                        Scenario
                        <select value={selectedScenario} onChange={(event) => setSelectedScenario(event.target.value)}>
                            {scenarios.map((scenario) => (
                                <option key={scenario.scenario_id} value={scenario.scenario_id}>
                                    {scenario.name}
                                </option>
                            ))}
                        </select>
                    </label>

                    <label>
                        Policy Mode
                        <select value={policyMode} onChange={(event) => setPolicyMode(event.target.value as PolicyMode)}>
                            {policyModes.map((mode) => (
                                <option key={mode} value={mode}>
                                    {mode}
                                </option>
                            ))}
                        </select>
                    </label>
                </div>

                <button className="run-button" onClick={() => void handleRun()} disabled={isLoading || !selectedScenario}>
                    {isLoading ? "Running scenario..." : "Run chaos scenario"}
                </button>

                {error && <p className="error">{error}</p>}
            </section>

            <section className="panel two-column">
                <div>
                    <h2>Scorecard</h2>
                    <p>Policy: {scorecard?.policy_mode ?? policyMode}</p>
                    <p>Average reliability delta: {scorecard ? formatDelta(scorecard.average_reliability_delta) : "-"}</p>
                    <p>Highest risk scenario: {scorecard?.highest_risk_scenario ?? "-"}</p>
                    <p>Best mitigation scenario: {bestMitigationScenario?.scenario_id ?? "-"}</p>
                </div>
                <div>
                    <h2>Last Run</h2>
                    <p>Scenario: {selectedScenarioLabel}</p>
                    <p>Run ID: {runResult?.run_id ?? "-"}</p>
                    <p>Delta: {runResult ? formatDelta(runResult.reliability_delta) : "-"}</p>
                </div>
            </section>

            <section className="panel">
                <h2>Incident Timeline</h2>
                {runResult?.events?.length ? (
                    <ol className="timeline">
                        {runResult.events.map((event) => (
                            <li key={`${event.step}-${event.phase}`}>
                                <strong>
                                    {event.step}. {event.phase}
                                </strong>
                                <p>{event.message}</p>
                            </li>
                        ))}
                    </ol>
                ) : (
                    <p>No run executed yet. Trigger a scenario to view event sequencing.</p>
                )}
            </section>
        </div>
    );
}
