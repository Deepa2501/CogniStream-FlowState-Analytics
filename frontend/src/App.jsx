import InsightsPanel from "./components/insights/InsightsPanel";
import { useMemo, useState } from "react";
import "remixicon/fonts/remixicon.css";

import DashboardLayout from "./components/layout/DashboardLayout";
import KPICard from "./components/dashboard/KPICard";
import DashboardFilters from "./components/filters/DashboardFilters";

import FocusTrendChart from "./components/charts/FocusTrendChart";
import ActivityDistributionChart from "./components/charts/ActivityDistributionChart";
import WorkflowActivityChart from "./components/charts/WorkflowActivityChart";

import mockKPIData from "./data/mockKPIData";
import mockInsightsData from "./data/mockInsightsData";

import {
  focusTrendData,
  activityDistributionData,
  workflowActivityData,
} from "./data/mockChartData";

import "./App.css";

function App() {
  const [dateRange, setDateRange] = useState("7");
  const [activityType, setActivityType] = useState("All");
  const [dataSource, setDataSource] = useState("All");

  const filteredFocusData = useMemo(() => {
    return focusTrendData.slice(-Number(dateRange));
  }, [dateRange]);

  const filteredDistributionData = useMemo(() => {
    return activityDistributionData.filter((item) => {
      const matchesActivity =
        activityType === "All" || item.activity === activityType;

      const matchesSource =
        dataSource === "All" || item.source === dataSource;

      return matchesActivity && matchesSource;
    });
  }, [activityType, dataSource]);

  const filteredWorkflowData = useMemo(() => {
    return workflowActivityData.filter((item) => {
      const matchesActivity =
        activityType === "All" || item.activity === activityType;

      const matchesSource =
        dataSource === "All" || item.source === dataSource;

      return matchesActivity && matchesSource;
    });
  }, [activityType, dataSource]);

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
          <p>Today's developer activity at a glance</p>
        </div>

        <div className="kpi-grid">
          {mockKPIData.map((item) => (
            <KPICard
              key={item.id}
              title={item.title}
              value={item.value}
              subtitle={item.subtitle}
              icon={item.icon}
              trend={item.trend}
            />
          ))}
        </div>

        <p className="demo-notice">
          * Demo data for preview purposes only.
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
          * All chart values are illustrative demo data.
        </p>
            </section>

      {/* Developer Insights */}
      <InsightsPanel data={mockInsightsData} />

    </DashboardLayout>
  );
}
export default App;
