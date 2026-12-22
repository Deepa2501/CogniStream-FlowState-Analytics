
const DashboardFilters = ({
  dateRange,
  setDateRange,
  activityType,
  setActivityType,
  dataSource,
  setDataSource,
}) => {
  return (
    <section className="dashboard-filters">
      <div className="filter-heading">
        <h3>Dashboard Filters</h3>
        <span>Customize your analytics view</span>
      </div>

      <div className="filter-controls">
        <div className="filter-group">
          <label htmlFor="dateRange">Date Range</label>
          <select
            id="dateRange"
            value={dateRange}
            onChange={(e) => setDateRange(e.target.value)}
          >
            <option value="7">Last 7 Days</option>
            <option value="14">Last 14 Days</option>
            <option value="30">Last 30 Days</option>
          </select>
        </div>

        <div className="filter-group">
          <label htmlFor="activityType">Activity Type</label>
          <select
            id="activityType"
            value={activityType}
            onChange={(e) => setActivityType(e.target.value)}
          >
            <option value="All">All Activities</option>
            <option value="Coding">Coding</option>
            <option value="Meetings">Meetings</option>
            <option value="Code Review">Code Review</option>
            <option value="Debugging">Debugging</option>
            <option value="Other">Other</option>
          </select>
        </div>

        <div className="filter-group">
          <label htmlFor="dataSource">Data Source</label>
          <select
            id="dataSource"
            value={dataSource}
            onChange={(e) => setDataSource(e.target.value)}
          >
            <option value="All">All Sources</option>
            <option value="GitHub">GitHub</option>
            <option value="Jira">Jira</option>
            <option value="Slack">Slack</option>
            <option value="VS Code">VS Code</option>
          </select>
        </div>
      </div>
    </section>
  );
};

export default DashboardFilters;
