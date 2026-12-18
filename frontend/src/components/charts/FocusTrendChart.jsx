
import { AreaChart } from "@tremor/react";
import { focusTrendData } from "../../data/mockChartData";

export default function FocusTrendChart() {
  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Focus Duration Trend</h3>
          <p>Daily focused hours throughout the week</p>
        </div>
        <span className="chart-period">Last 7 Days</span>
      </div>

      <AreaChart
        className="h-72"
        data={focusTrendData}
        index="day"
        categories={["focusHours"]}
        colors={["blue"]}
        valueFormatter={(value) => `${value} hrs`}
        showLegend={false}
        showGridLines={true}
        yAxisWidth={45}
      />
    </div>
  );
}
