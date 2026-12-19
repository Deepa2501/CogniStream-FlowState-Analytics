
const dailyFocusHours = [
  4.2, 5.1, 4.8, 6.0, 5.5, 6.4, 5.8,
  4.5, 5.3, 6.1, 4.9, 5.7, 6.2, 5.4,
  4.7, 5.9, 6.3, 5.2, 4.6, 6.5, 5.6,
  5.0, 6.1, 5.4, 4.8, 6.2, 5.7, 5.1,
  6.4, 5.8,
];

export const focusTrendData = dailyFocusHours.map(
  (focusHours, index) => ({
    day: `Day ${index + 1}`,
    focusHours,
  })
);

export const activityDistributionData = [
  { activity: "Coding", hours: 18, source: "GitHub" },
  { activity: "Meetings", hours: 6, source: "Slack" },
  { activity: "Code Review", hours: 5, source: "GitHub" },
  { activity: "Debugging", hours: 4, source: "VS Code" },
  { activity: "Other", hours: 3, source: "Jira" },
];

export const workflowActivityData = [
  { hour: "9 AM", activities: 12, source: "VS Code", activity: "Coding" },
  { hour: "10 AM", activities: 18, source: "GitHub", activity: "Code Review" },
  { hour: "11 AM", activities: 24, source: "VS Code", activity: "Coding" },
  { hour: "12 PM", activities: 15, source: "Slack", activity: "Meetings" },
  { hour: "1 PM", activities: 8, source: "Jira", activity: "Other" },
  { hour: "2 PM", activities: 21, source: "VS Code", activity: "Debugging" },
  { hour: "3 PM", activities: 26, source: "GitHub", activity: "Coding" },
  { hour: "4 PM", activities: 19, source: "GitHub", activity: "Code Review" },
  { hour: "5 PM", activities: 14, source: "Slack", activity: "Meetings" },
];
