export default function StatCard({ icon, title, value, subtitle }) {
  return (
    <div className="stat-card">
      <div className="stat-icon">{icon}</div>
      <span>{title}</span>
      <h2>{value}</h2>
      <small>{subtitle}</small>
    </div>
  );
}
