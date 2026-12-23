
import { useMemo, useState } from "react";
import "remixicon/fonts/remixicon.css";

import DashboardLayout from "./components/layout/DashboardLayout";
import KPICard from "./components/dashboard/KPICard";
import DashboardFilters from "./components/filters/DashboardFilters";

import FocusTrendChart from "./components/charts/FocusTrendChart";
import ActivityDistributionChart from "./components/charts/ActivityDistributionChart";
import WorkflowActivityChart from "./components/charts/WorkflowActivityChart";

import InsightsPanel from "./components/insights/InsightsPanel";
import generateInsights from "./utils/generateInsights";
import { activityRecords } from "./data/mockChartData";

import "./App.css";


function App() {
  const [dateRange, setDateRange] = useState("7");
  const [activityType, setActivityType] = useState("All");
  const [dataSource, setDataSource] = useState("All");

  // Apply all selected filters to the same activity records
  const filteredRecords = useMemo(() => {
    return activityRecords.filter((item) => {
      const matchesDate =
        item.dateIndex > 30 - Number(dateRange);

      const matchesActivity =
        activityType === "All" ||
        item.activity === activityType;

      const matchesSource =
        dataSource === "All" ||
        item.source === dataSource;

      return (
        matchesDate &&
        matchesActivity &&
        matchesSource
      );
    });
  }, [dateRange, activityType, dataSource]);

  // Generate insights from filtered records
  const filteredInsights = useMemo(() => {
    return generateInsights(filteredRecords);
  }, [filteredRecords]);

  // Calculate KPI metrics from filtered records

  const kpiMetrics = useMemo(() => {
    const totalFocusHours = filteredRecords.reduce(
      (total, item) => total + item.focusHours,
      0
    );

    const totalContextSwitches = filteredRecords.reduce(
      (total, item) => total + item.contextSwitches,
      0
    );

    const totalInterruptions = filteredRecords.reduce(
      (total, item) => total + item.interruptions,
      0
    );

    const averageFlowScore =
      filteredRecords.length > 0
        ? filteredRecords.reduce(
            (total, item) => total + item.flowScore,
            0
          ) / filteredRecords.length
        : 0;

    return {
      focusHours: totalFocusHours,
      flowScore: averageFlowScore,
      contextSwitches: totalContextSwitches,
      interruptions: totalInterruptions,
    };
  }, [filteredRecords]);

  const formatDuration = (hours) => {
    const wholeHours = Math.floor(hours);
    const minutes = Math.round((hours % 1) * 60);

    return `${wholeHours}h ${minutes}m`;
  };

  const kpiData = [
    {
      id: 1,
      title: "Focus Duration",
      value: formatDuration(kpiMetrics.focusHours),
      subtitle: `Selected ${dateRange}-day period`,
      icon: "ri-time-line",
      trend: "Demo metric",
    },
    {
      id: 2,
      title: "Flow Score",
      value: `${Math.round(kpiMetrics.flowScore)}%`,
      subtitle: "Average flow score",
      icon: "ri-flashlight-line",
      trend: "Demo metric",
    },
    {
      id: 3,
      title: "Context Switches",
      value: kpiMetrics.contextSwitches,
      subtitle: "Total context switches",
      icon: "ri-repeat-line",
      trend: "Demo metric",
    },
    {
      id: 4,
      title: "Interruptions",
      value: kpiMetrics.interruptions,
      subtitle: "Total interruptions",
      icon: "ri-notification-3-line",
      trend: "Demo metric",
    },
  ];

  // Prepare focus trend chart
  const filteredFocusData = useMemo(() => {
    const grouped = {};

    filteredRecords.forEach((item) => {
      if (!grouped[item.day]) {
        grouped[item.day] = 0;
      }

      grouped[item.day] += item.focusHours;
    });

    return Object.entries(grouped).map(
      ([day, focusHours]) => ({
        day,
        focusHours: Number(focusHours.toFixed(2)),
      })
    );
  }, [filteredRecords]);

  // Prepare activity distribution chart
  const filteredDistributionData = useMemo(() => {
    const grouped = {};

    filteredRecords.forEach((item) => {
      grouped[item.activity] =
        (grouped[item.activity] || 0) + item.hours;
    });

    return Object.entries(grouped).map(
      ([activity, hours]) => ({
        activity,
        hours: Number(hours.toFixed(2)),
      })
    );
  }, [filteredRecords]);

  // Prepare hourly workflow chart
  const filteredWorkflowData = useMemo(() => {
    const grouped = {};

    filteredRecords.forEach((item) => {
      const key = item.hour;

      if (!grouped[key]) {
        grouped[key] = 0;
      }

      grouped[key] += item.activities;
    });

    return Object.entries(grouped).map(
      ([hour, activities]) => ({
        hour,
        activities,
      })
    );
  }, [filteredRecords]);

  return (
    <DashboardLayout>
      <div className="welcome-section">
        <h2>Welcome to CogniStream 👋</h2>
        <p>
          Your developer workflow intelligence dashboard is ready.
        </p>
      </div>

      <DashboardFilters
        dateRange={dateRange}
        setDateRange={setDateRange}
        activityType={activityType}
        setActivityType={setActivityType}
        dataSource={dataSource}
        setDataSource={setDataSource}
      />

      <section className="kpi-section">
        <div className="section-heading">
          <h2>Workflow Overview</h2>
          <p>Developer activity based on selected filters</p>
        </div>

        <div className="kpi-grid">
          {kpiData.map((item) => (
            <KPICard
              key={item.id}
              title={item.title}
              value={item.value}
              subtitle={item.subtitle}
              icon={<i className={item.icon} />}
              trend={item.trend}
            />
          ))}
        </div>

        <p className="demo-notice">
          * All metrics are illustrative demo data.
        </p>
      </section>

      <section className="charts-section">
        <div className="section-heading">
          <h2>Analytics & Trends</h2>
          <p>Visual insights into your developer workflow</p>
        </div>

        <div className="charts-grid">
          <FocusTrendChart
            data={filteredFocusData}
            dateRange={dateRange}
          />

          <ActivityDistributionChart
            data={filteredDistributionData}
          />
        </div>

        <div className="workflow-chart">
          <WorkflowActivityChart
            data={filteredWorkflowData}
          />
        </div>

        <p className="demo-notice">
          * Chart values are illustrative demo data.
        </p>
      </section>

      <InsightsPanel data={filteredInsights} />
    </DashboardLayout>
  );
}

export default App;
