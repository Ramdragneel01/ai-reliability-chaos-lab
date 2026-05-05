import type { ScorecardScenarioEntry } from "./types";

export function formatDelta(value: number): string {
    const prefix = value >= 0 ? "+" : "";
    return `${prefix}${value.toFixed(4)}`;
}

export function highestFailureReduction(entries: ScorecardScenarioEntry[]): ScorecardScenarioEntry | null {
    if (!entries.length) {
        return null;
    }
    return entries.reduce((best, current) => {
        const bestDrop = best.before_failure_rate - best.after_failure_rate;
        const currentDrop = current.before_failure_rate - current.after_failure_rate;
        return currentDrop > bestDrop ? current : best;
    });
}
