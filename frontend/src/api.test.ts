import { describe, expect, it } from "vitest";

import { getApiBase } from "./api";

describe("api configuration", () => {
    it("provides a non-empty API base URL", () => {
        expect(getApiBase().length).toBeGreaterThan(0);
    });
});
