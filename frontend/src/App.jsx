import { CircleAlert, RefreshCw } from "lucide-react";

import Footer from "./components/Footer";
import Sidebar from "./components/Sidebar";
import Topbar from "./components/Topbar";
import { useDashboard } from "./hooks/useDashboard";
import ChatbotSection from "./sections/ChatbotSection";
import MatchesSection from "./sections/MatchesSection";
import OverviewSection from "./sections/OverviewSection";
import PlayersSection from "./sections/PlayersSection";
import PredictionSection from "./sections/PredictionSection";
import TeamsSection from "./sections/TeamsSection";

import "./App.css";

export default function App() {
  const { data, loading, error } = useDashboard();
  const { teams, teamStats, batting, bowling, matches, totalMatches } = data;

  return (
    <div className="app">
      <Sidebar />

      <main className="main-content">
        <Topbar />

        {error && (
          <div className="error-message">
            <CircleAlert size={20} />
            {error}
          </div>
        )}

        {loading ? (
          <div className="loading">
            <RefreshCw className="spin" size={30} />
            <p>Loading CricketIQ data...</p>
          </div>
        ) : (
          <>
            <OverviewSection
              teamCount={teams.length}
              matchCount={totalMatches}
              topBatter={batting[0]}
              topBowler={bowling[0]}
            />
            <TeamsSection teamStats={teamStats} />
            <PlayersSection batting={batting} bowling={bowling} />
            <MatchesSection matches={matches} />
            <PredictionSection teams={teams} />
            <ChatbotSection />
          </>
        )}

        <Footer />
      </main>
    </div>
  );
}
