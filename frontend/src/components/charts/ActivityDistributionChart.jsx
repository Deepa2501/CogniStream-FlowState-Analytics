
import { DonutChart } from "@tremor/react";

export default function ActivityDistributionChart({ data }) {
  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Activity Distribution</h3>
          <p>Time spent across different activities</p>
        </div>
        <span className="chart-period">Filtered View</span>
      </div>

      {data.length > 0 ? (
        <DonutChart
          className="mt-6 h-72"
          data={data}
          category="hours"
          index="activity"
          valueFormatter={(value) => `${value} hrs`}
          colors={["blue", "cyan", "indigo", "violet", "slate"]}
          showLabel={true}
        />
      ) : (
        <p className="empty-chart-message">
          No activity data available for this filter.
        </p>
      )}
    </div>
  );
}
