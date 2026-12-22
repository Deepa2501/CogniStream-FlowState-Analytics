
export default function Header() {
  return (
    <header className="dashboard-header">
      <div className="header-title">
        <h1>Developer Analytics</h1>
        <p>Monitor your team's focus, productivity and workflow.</p>
      </div>

      <div className="header-actions">
        <div className="header-status">
          <span className="status-dot"></span>
          Analytics Active
        </div>

        <button className="notification-button" aria-label="Notifications">
          ♧
        </button>

        <div className="header-avatar">S</div>
      </div>
    </header>
  );
}
