
export default function KPICard({
  title,
  value,
  subtitle,
  icon,
  trend,
}) {
  return (
    <div className="kpi-card">
      <div className="kpi-card-top">
        <span className="kpi-icon">{icon}</span>
        <span className="kpi-trend">{trend}</span>
      </div>

      <p className="kpi-title">{title}</p>
      <h2 className="kpi-value">{value}</h2>
      <p className="kpi-subtitle">{subtitle}</p>
    </div>
  );
}
