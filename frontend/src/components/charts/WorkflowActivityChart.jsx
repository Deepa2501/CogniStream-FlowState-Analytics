
import { BarChart } from "@tremor/react";
import { workflowActivityData } from "../../data/mockChartData";

export default function WorkflowActivityChart() {
  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Hourly Workflow Activity</h3>
          <p>Developer activity throughout the day</p>
        </div>
        <span className="chart-period">Today</span>
      </div>

      <BarChart
        className="h-72"
        data={workflowActivityData}
        index="hour"
        categories={["activities"]}
        colors={["blue"]}
        valueFormatter={(value) => `${value}`}
        showLegend={false}
        showGridLines={true}
        yAxisWidth={45}
      />
    </div>
  );
}
