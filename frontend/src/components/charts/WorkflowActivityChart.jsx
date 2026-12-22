
import { BarChart } from "@tremor/react";

export default function WorkflowActivityChart({ data }) {
  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Hourly Workflow Activity</h3>
          <p>Developer activity throughout the day</p>
        </div>
        <span className="chart-period">Filtered View</span>
      </div>

      {data.length > 0 ? (
        <BarChart
          className="h-72"
          data={data}
          index="hour"
          categories={["activities"]}
          colors={["blue"]}
          valueFormatter={(value) => `${value}`}
          showLegend={false}
          showGridLines={true}
          yAxisWidth={45}
        />
      ) : (
        <p className="empty-chart-message">
          No workflow activity available.
        </p>
      )}
    </div>
  );
}
