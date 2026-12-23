
const generateInsights = (records) => {
  if (!records || records.length === 0) {
    return [];
  }

  const totalFocusHours = records.reduce(
    (sum, item) => sum + item.focusHours,
    0
  );

  const averageFlowScore =
    records.reduce((sum, item) => sum + item.flowScore, 0) /
    records.length;

  const totalInterruptions = records.reduce(
    (sum, item) => sum + item.interruptions,
    0
  );

  const totalContextSwitches = records.reduce(
    (sum, item) => sum + item.contextSwitches,
    0
  );

  const uniqueDays = new Set(
    records.map((item) => item.day)
  ).size;

  const averageDailyFocus =
    uniqueDays > 0 ? totalFocusHours / uniqueDays : 0;

  return [
    {
      id: 1,
      category: "Productivity",
      title:
        averageFlowScore >= 80
          ? "Strong Workflow Performance"
          : "Productivity Improvement Opportunity",
      description:
        `Your average flow score is ${Math.round(averageFlowScore)}% ` +
        `across ${records.length} filtered activity records.`,
      recommendation:
        averageFlowScore >= 80
          ? "Continue maintaining focused work sessions and consistent development routines."
          : "Try prioritizing important development tasks and reducing unnecessary workflow disruptions.",
      priority: averageFlowScore >= 80 ? "Positive" : "Medium",
    },
    {
      id: 2,
      category: "Focus",
      title: "Focus Duration Analysis",
      description:
        `You recorded ${totalFocusHours.toFixed(1)} focused hours, ` +
        `averaging ${averageDailyFocus.toFixed(1)} hours per active day.`,
      recommendation:
        "Maintain structured focus sessions and schedule short recovery breaks between demanding tasks.",
      priority: averageDailyFocus >= 4 ? "Positive" : "Medium",
    },
    {
      id: 3,
      category: "Interruptions",
      title: "Interruption Activity",
      description:
        `${totalInterruptions} interruptions were recorded ` +
        `across the currently selected activity records.`,
      recommendation:
        totalInterruptions > records.length * 3
          ? "Consider notification-free periods and protected focus blocks to reduce interruptions."
          : "Continue monitoring interruptions and protect your most important focus periods.",
      priority:
        totalInterruptions > records.length * 3
          ? "High"
          : "Medium",
    },
    {
      id: 4,
      category: "Context Switching",
      title: "Context Switching Analysis",
      description:
        `${totalContextSwitches} context switches were recorded ` +
        `in the selected dataset.`,
      recommendation:
        totalContextSwitches > records.length * 3
          ? "Group similar development tasks together to reduce frequent transitions."
          : "Continue organizing related tasks into focused work blocks.",
      priority:
        totalContextSwitches > records.length * 3
          ? "High"
          : "Medium",
    },
  ];
};

export default generateInsights;
