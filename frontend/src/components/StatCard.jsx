export default function StatCard({ icon, title, value, subtitle, highlight }) {
  return (
    <div className="stat-card">
      <div className="stat-top">
        <span className="stat-title">{title}</span>
        <div className="stat-icon">{icon}</div>
      </div>

      <h2 title={String(value)}>{value}</h2>

      <small>
        {highlight && <b>{highlight}</b>}
        {subtitle}
      </small>
    </div>
  );
}
