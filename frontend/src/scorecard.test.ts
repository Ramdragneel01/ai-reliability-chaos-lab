import { describe, expect, it } from "vitest";

import { formatDelta, highestFailureReduction } from "./scorecard";

describe("scorecard helpers", () => {
    it("formats positive and negative deltas", () => {
        expect(formatDelta(0.12345)).toBe("+0.1235");
        expect(formatDelta(-0.4)).toBe("-0.4000");
    });

    it("finds highest failure reduction", () => {
        const best = highestFailureReduction([
            { scenario_id: "a", reliability_delta: 0.2, before_failure_rate: 0.4, after_failure_rate: 0.2 },
            { scenario_id: "b", reliability_delta: 0.1, before_failure_rate: 0.5, after_failure_rate: 0.45 },
            { scenario_id: "c", reliability_delta: 0.3, before_failure_rate: 0.6, after_failure_rate: 0.1 }
        ]);

        expect(best?.scenario_id).toBe("c");
    });
});
