import { describe, expect, it } from "vitest";
import generateInsights from "./generateInsights";

const makeRecord = (overrides = {}) => ({
  focusHours: 2,
  flowScore: 85,
  interruptions: 1,
  contextSwitches: 1,
  day: "Monday",
  ...overrides,
});

describe("generateInsights", () => {
  it("returns an empty array when records are empty", () => {
    expect(generateInsights([])).toEqual([]);
  });

  it("returns an empty array for null or undefined records", () => {
    expect(generateInsights(null)).toEqual([]);
    expect(generateInsights(undefined)).toEqual([]);
  });

  it("generates all four insight categories", () => {
    const insights = generateInsights([makeRecord()]);

    expect(insights).toHaveLength(4);
    expect(insights.map((item) => item.category)).toEqual([
      "Productivity",
      "Focus",
      "Interruptions",
      "Context Switching",
    ]);
  });

  it("calculates total focus hours and daily average", () => {
    const records = [
      makeRecord({ focusHours: 2, day: "Monday" }),
      makeRecord({ focusHours: 4, day: "Tuesday" }),
    ];

    const insights = generateInsights(records);

    expect(insights[1].description).toContain("6.0 focused hours");
    expect(insights[1].description).toContain("3.0 hours per active day");
  });

  it("marks productivity as positive for a high flow score", () => {
    const insights = generateInsights([makeRecord({ flowScore: 90 })]);

    expect(insights[0].priority).toBe("Positive");
  });

  it("marks high interruptions with high priority", () => {
    const insights = generateInsights([
      makeRecord({ interruptions: 4 }),
    ]);

    expect(insights[2].priority).toBe("High");
  });

  it("marks high context switching with high priority", () => {
    const insights = generateInsights([
      makeRecord({ contextSwitches: 4 }),
    ]);

    expect(insights[3].priority).toBe("High");
  });
});
