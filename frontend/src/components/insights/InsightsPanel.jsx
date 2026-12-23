
const iconMap = {
  Productivity: "ri-line-chart-line",
  Focus: "ri-focus-3-line",
  Interruptions: "ri-notification-3-line",
  "Context Switching": "ri-node-tree",
};

const InsightsPanel = ({ data = [] }) => {
  return (
    <section className="insights-section">
      <div className="section-heading">
        <h2>Developer Insights & Recommendations</h2>
        <p>
          Understand your workflow and discover opportunities to improve.
        </p>
      </div>

      {data.length === 0 ? (
        <div className="empty-chart-message">
          No insights available for the selected filters.
        </div>
      ) : (
        <div className="insights-grid">
          {data.map((insight) => (
            <article className="insight-card" key={insight.id}>
              <div className="insight-card-header">
                <div className="insight-icon">
                  <i
                    className={iconMap[insight.category]}
                    aria-hidden="true"
                  />
                </div>

                <span
                  className={`insight-priority priority-${insight.priority.toLowerCase()}`}
                >
                  {insight.priority}
                </span>
              </div>

              <span className="insight-category">
                {insight.category}
              </span>

              <h3>{insight.title}</h3>

              <p className="insight-description">
                {insight.description}
              </p>

              <div className="insight-recommendation">
                <strong>Recommendation</strong>
                <p>{insight.recommendation}</p>
              </div>
            </article>
          ))}
        </div>
      )}

      <p className="demo-notice">
        * Insights and recommendations are generated from
        illustrative demo data.
      </p>
    </section>
  );
};

export default InsightsPanel;
