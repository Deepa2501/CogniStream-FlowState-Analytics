
import { DonutChart } from "@tremor/react";
import { activityDistributionData } from "../../data/mockChartData";

export default function ActivityDistributionChart() {
  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Activity Distribution</h3>
          <p>Time spent across different activities</p>
        </div>
        <span className="chart-period">This Week</span>
      </div>

      <DonutChart
        className="mt-6 h-72"
        data={activityDistributionData}
        category="hours"
        index="activity"
        valueFormatter={(value) => `${value} hrs`}
        colors={["blue", "cyan", "indigo", "violet", "slate"]}
        showLabel={true}
      />
    </div>
  );
}
