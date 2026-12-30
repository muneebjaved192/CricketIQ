import {
  CalendarDays, LayoutDashboard, MessageSquare, Sparkles, Trophy, Users, UserRound
} from "lucide-react";

import { useActiveSection } from "../hooks/useActiveSection";

const GROUPS = [
  {
    label: "Analytics",
    links: [
      { id: "overview", label: "Overview", Icon: LayoutDashboard },
      { id: "teams", label: "Teams", Icon: Users },
      { id: "players", label: "Players", Icon: UserRound },
      { id: "matches", label: "Matches", Icon: CalendarDays }
    ]
  },
  {
    label: "Intelligence",
    links: [
      { id: "prediction", label: "AI Prediction", Icon: Sparkles },
      { id: "chatbot", label: "AI Chatbot", Icon: MessageSquare }
    ]
  }
];

const IDS = GROUPS.flatMap((group) => group.links.map((link) => link.id));

export default function Sidebar({ ready }) {
  const active = useActiveSection(IDS, ready);

  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Trophy size={20} />
        </div>

        <div>
          <strong>CricketIQ</strong>
          <span>PSL Intelligence</span>
        </div>
      </div>

      <nav className="nav" aria-label="Dashboard sections">
        {GROUPS.map((group) => (
          <div className="nav-group" key={group.label}>
            <span className="nav-label">{group.label}</span>

            {group.links.map(({ id, label, Icon }) => (
              <a
                key={id}
                href={`#${id}`}
                className={active === id ? "nav-item active" : "nav-item"}
                aria-current={active === id ? "location" : undefined}
              >
                <Icon size={17} /> {label}
              </a>
            ))}
          </div>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <strong>PSL Data Dashboard</strong>
        <span>Powered by Machine Learning</span>
      </div>
    </aside>
  );
}
