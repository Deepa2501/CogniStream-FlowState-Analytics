
import { AreaChart } from "@tremor/react";

export default function FocusTrendChart({ data, dateRange }) {
  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Focus Duration Trend</h3>
          <p>Daily focused hours throughout the selected period</p>
        </div>
        <span className="chart-period">Last {dateRange} Days</span>
      </div>

      {data.length > 0 ? (
        <AreaChart
          className="h-72"
          data={data}
          index="day"
          categories={["focusHours"]}
          colors={["blue"]}
          valueFormatter={(value) => `${value} hrs`}
          showLegend={false}
          showGridLines={true}
          yAxisWidth={45}
        />
      ) : (
        <p className="empty-chart-message">
          No focus data available for this period.
        </p>
      )}
    </div>
  );
}
