import { Moon, Sun } from "lucide-react";

import { useTheme } from "../hooks/useTheme";

export default function Topbar({ loading, offline }) {
  const { theme, toggleTheme } = useTheme();
  const nextTheme = theme === "dark" ? "light" : "dark";
  const state = loading
    ? { className: "status pending", label: "Connecting" }
    : offline
      ? { className: "status offline", label: "API offline" }
      : { className: "status", label: "System online" };

  return (
    <header className="topbar">
      <div>
        <span className="breadcrumb">Dashboard / Overview</span>
        <h1>PSL Performance Dashboard</h1>
        <p>Pakistan Super League analytics and match intelligence</p>
      </div>

      <div className="topbar-right">
        <span className={state.className} role="status">
          <span></span>
          {state.label}
        </span>

        <button
          type="button"
          className="theme-toggle"
          onClick={toggleTheme}
          aria-label={`Switch to ${nextTheme} theme`}
          title={`Switch to ${nextTheme} theme`}
        >
          {theme === "dark" ? <Sun size={16} /> : <Moon size={16} />}
        </button>

        <div className="avatar" aria-hidden="true">CI</div>
      </div>
    </header>
  );
}
