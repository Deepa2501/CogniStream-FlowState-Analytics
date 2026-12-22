
const activityTypes = [
  {
    activity: "Coding",
    source: "GitHub",
    baseHours: 3.2,
    focusRatio: 0.95,
  },
  {
    activity: "Meetings",
    source: "Slack",
    baseHours: 1.1,
    focusRatio: 0,
  },
  {
    activity: "Code Review",
    source: "GitHub",
    baseHours: 0.9,
    focusRatio: 0.85,
  },
  {
    activity: "Debugging",
    source: "VS Code",
    baseHours: 1.2,
    focusRatio: 0.9,
  },
  {
    activity: "Other",
    source: "Jira",
    baseHours: 0.6,
    focusRatio: 0.2,
  },
];

// Generate 30 days of illustrative demo activity records
export const activityRecords = Array.from(
  { length: 30 },
  (_, dayIndex) =>
    activityTypes.map((type, activityIndex) => {
      const variation =
        ((dayIndex * 7 + activityIndex * 3) % 9) / 10;

      const hours = Number(
        (type.baseHours + variation).toFixed(2)
      );

      const contextSwitches =
        2 + ((dayIndex + activityIndex * 2) % 5);

      const interruptions =
        1 + ((dayIndex * 2 + activityIndex) % 4);

      const flowScore = Math.min(
        98,
        65 + ((dayIndex * 3 + activityIndex * 5) % 30)
      );

      return {
        id: `${dayIndex + 1}-${activityIndex + 1}`,
        dateIndex: dayIndex + 1,
        day: `Day ${dayIndex + 1}`,
        hour: `${9 + activityIndex * 2} AM`,
        activity: type.activity,
        source: type.source,
        hours,
        focusHours: Number(
          (hours * type.focusRatio).toFixed(2)
        ),
        activities: 5 + ((dayIndex + activityIndex * 4) % 22),
        flowScore,
        contextSwitches,
        interruptions,
      };
    })
).flat();
