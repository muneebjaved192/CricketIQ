export default function Topbar() {
  return (
    <header className="topbar">
      <div>
        <span className="breadcrumb">DASHBOARD / OVERVIEW</span>
        <h1>PSL Performance Dashboard</h1>
        <p>Pakistan Super League analytics and match intelligence</p>
      </div>

      <div className="topbar-right">
        <span className="status">
          <span></span> SYSTEM ONLINE
        </span>

        <div className="avatar">CI</div>
      </div>
    </header>
  );
}
