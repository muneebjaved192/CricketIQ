import {
  Activity, CalendarDays, MessageCircle, TrendingUp, Trophy, Users, Zap
} from "lucide-react";

const LINKS = [
  { href: "#overview", label: "Overview", Icon: Activity },
  { href: "#teams", label: "Teams", Icon: Users },
  { href: "#players", label: "Players", Icon: TrendingUp },
  { href: "#matches", label: "Matches", Icon: CalendarDays },
  { href: "#prediction", label: "AI Prediction", Icon: Zap },
  { href: "#chatbot", label: "AI Chatbot", Icon: MessageCircle }
];

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Trophy size={25} />
        </div>

        <div>
          <h2>CricketIQ</h2>
          <span>PSL INTELLIGENCE</span>
        </div>
      </div>

      <div className="nav-label">MAIN MENU</div>

      {LINKS.map(({ href, label, Icon }, index) => (
        <a key={href} href={href} className={index === 0 ? "nav-item active" : "nav-item"}>
          <Icon size={19} /> {label}
        </a>
      ))}

      <div className="sidebar-bottom">
        <div className="live-dot"></div>
        <span>PSL DATA DASHBOARD</span>
        <small>Powered by Machine Learning</small>
      </div>
    </aside>
  );
}
