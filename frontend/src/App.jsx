
import { useEffect, useState } from "react";
import axios from "axios";
import {
  Activity, Trophy, Users, Target, RefreshCw,
  Search, Zap, TrendingUp, CalendarDays, CircleAlert,
  MessageCircle, Send
} from "lucide-react";

import {
  ResponsiveContainer, BarChart, Bar, XAxis,
  YAxis, Tooltip, CartesianGrid
} from "recharts";

import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

// Extract an array from different possible API response formats
function getArray(data, possibleKeys = []) {
  if (Array.isArray(data)) return data;

  if (data && typeof data === "object") {
    for (const key of possibleKeys) {
      if (Array.isArray(data[key])) return data[key];
    }

    const arrayValue = Object.values(data).find(Array.isArray);
    if (arrayValue) return arrayValue;
  }

  return [];
}

// Convert team API values into simple team names
function getTeamName(team) {
  if (typeof team === "string") return team;

  return (
    team?.Team ||
    team?.team ||
    team?.name ||
    team?.team_name ||
    ""
  );
}

function App() {
  // Chatbot state
  const [chatMessages, setChatMessages] = useState([
    {
      role: "assistant",
      content:
        "Hello! I am CricketIQ AI. Ask me anything about PSL, teams, players, or our ML model."
    }
  ]);

  const [chatInput, setChatInput] = useState("");
  const [chatLoading, setChatLoading] = useState(false);

  // Send question to FastAPI RAG endpoint
  const sendChatMessage = async () => {
    const question = chatInput.trim();

    if (!question || chatLoading) return;

    setChatMessages((previous) => [
      ...previous,
      { role: "user", content: question }
    ]);

    setChatInput("");
    setChatLoading(true);

    try {
      const response = await axios.post(
        `${API}/chat`,
        { question }
      );

      setChatMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: response.data.answer,
          sources: response.data.sources || []
        }
      ]);
    } catch (error) {
      setChatMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
            error.response?.data?.detail ||
            "Sorry, something went wrong. Please try again."
        }
      ]);
    } finally {
      setChatLoading(false);
    }
  };

  const handleChatSubmit = (e) => {
    e.preventDefault();
    sendChatMessage();
  };

  const [teams, setTeams] = useState([]);
  const [teamStats, setTeamStats] = useState([]);
  const [batting, setBatting] = useState([]);
  const [bowling, setBowling] = useState([]);
  const [matches, setMatches] = useState([]);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [prediction, setPrediction] = useState(null);
  const [predicting, setPredicting] = useState(false);

  const [form, setForm] = useState({
    Team1: "",
    Team2: "",
    Venue: "Dubai International Cricket Stadium",
    Toss_Winner: "",
    Toss_Decision: "field",
    Season: "2026",
  });

  useEffect(() => {
    async function loadDashboard() {
      try {
        const [
          teamRes,
          statsRes,
          battingRes,
          bowlingRes,
          matchesRes
        ] = await Promise.all([
          axios.get(`${API}/teams`),
          axios.get(`${API}/team-stats`),
          axios.get(`${API}/top-run-scorers`),
          axios.get(`${API}/top-wicket-takers`),
          axios.get(`${API}/matches`)
        ]);

        // Teams
        const teamData = getArray(teamRes.data, [
          "teams",
          "team_names"
        ]);

        setTeams(teamData.map(getTeamName).filter(Boolean));

        // Team statistics
        const statsData = getArray(statsRes.data, [
          "team_statistics",
          "team_stats",
          "data"
        ]);

        setTeamStats(
          statsData.map((item) => ({
            ...item,
            team: item.team || item.Team || item.team_name || "Unknown",
            matches_won: Number(
              item.matches_won ?? item.Wins ?? item.wins ?? 0
            ),
            matches_played: Number(
              item.matches_played ?? item.Matches ?? item.matches ?? 0
            ),
            win_rate: Number(item.win_rate ?? item.Win_Rate ?? 0)
          }))
        );

        // Batting statistics
        const battingData = getArray(battingRes.data, [
          "top_run_scorers",
          "batting",
          "players",
          "data"
        ]);

        setBatting(battingData);

        // Bowling statistics
        const bowlingData = getArray(bowlingRes.data, [
          "top_wicket_takers",
          "bowling",
          "players",
          "data"
        ]);

        setBowling(bowlingData);

        // Match records
        const matchData = getArray(matchesRes.data, [
          "matches",
          "match_records",
          "data"
        ]);

        setMatches(matchData);

        setError("");
      } catch (err) {
        console.error("Dashboard API Error:", err);

        setError(
          "Dashboard data load nahi ho saka. Backend aur API responses check karein."
        );
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;

    setForm((prev) => {
      const updated = {
        ...prev,
        [name]: value
      };

      if (name === "Team1" || name === "Team2") {
        if (
          updated.Toss_Winner &&
          updated.Toss_Winner !== updated.Team1 &&
          updated.Toss_Winner !== updated.Team2
        ) {
          updated.Toss_Winner = "";
        }
      }

      return updated;
    });
  };

  const handlePrediction = async (e) => {
    e.preventDefault();

    if (!form.Team1 || !form.Team2 || !form.Toss_Winner) {
      alert("Please select both teams and toss winner.");
      return;
    }

    if (form.Team1 === form.Team2) {
      alert("Please select two different teams.");
      return;
    }

    try {
      setPredicting(true);
      setPrediction(null);

      const response = await axios.post(
        `${API}/predict`,
        form
      );

      setPrediction(response.data);
    } catch (err) {
      console.error("Prediction Error:", err);

      alert(
        err.response?.data?.detail ||
        "Prediction failed. Please check backend."
      );
    } finally {
      setPredicting(false);
    }
  };

  const topBatsman = batting[0];
  const topBowler = bowling[0];

  const batsmanName =
    topBatsman?.Player || topBatsman?.player || "N/A";

  const bowlerName =
    topBowler?.Player || topBowler?.player || "N/A";

  const batsmanRuns =
    topBatsman?.Runs_Clean ??
    topBatsman?.Runs ??
    0;

  const bowlerWickets =
    topBowler?.Wkts_Clean ??
    topBowler?.Wickets ??
    topBowler?.Wkts ??
    0;

  return (
    <div className="app">

      {/* SIDEBAR */}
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

        <a href="#overview" className="nav-item active">
          <Activity size={19} /> Overview
        </a>

        <a href="#teams" className="nav-item">
          <Users size={19} /> Teams
        </a>

        <a href="#players" className="nav-item">
          <TrendingUp size={19} /> Players
        </a>

        <a href="#matches" className="nav-item">
          <CalendarDays size={19} /> Matches
        </a>

        <a href="#prediction" className="nav-item">
          <Zap size={19} /> AI Prediction
        </a>

        <a href="#chatbot" className="nav-item">
          <MessageCircle size={19} /> AI Chatbot
        </a>

        <div className="sidebar-bottom">
          <div className="live-dot"></div>
          <span>PSL DATA DASHBOARD</span>
          <small>Powered by Machine Learning</small>
        </div>
      </aside>

      {/* MAIN CONTENT */}
      <main className="main-content">

        <header className="topbar">
          <div>
            <span className="breadcrumb">
              DASHBOARD / OVERVIEW
            </span>

            <h1>PSL Performance Dashboard</h1>

            <p>
              Pakistan Super League analytics and match intelligence
            </p>
          </div>

          <div className="topbar-right">
            <span className="status">
              <span></span> SYSTEM ONLINE
            </span>

            <div className="avatar">CI</div>
          </div>
        </header>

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

            {/* OVERVIEW CARDS */}
            <section id="overview" className="stats-grid">

              <StatCard
                icon={<Users />}
                title="Total Teams"
                value={teams.length}
                subtitle="Teams in dataset"
              />

              <StatCard
                icon={<CalendarDays />}
                title="Total Matches"
                value={matches.length}
                subtitle="Available match records"
              />

              <StatCard
                icon={<Trophy />}
                title="Top Run Scorer"
                value={batsmanName}
                subtitle={`${batsmanRuns} runs`}
              />

              <StatCard
                icon={<Target />}
                title="Top Wicket Taker"
                value={bowlerName}
                subtitle={`${bowlerWickets} wickets`}
              />

            </section>

            {/* TEAM PERFORMANCE */}
            <section id="teams" className="section">

              <div className="section-heading">
                <div>
                  <span className="section-tag">
                    TEAM ANALYTICS
                  </span>

                  <h2>Team Performance</h2>
                </div>

                <span className="record-label">
                  Historical Data
                </span>
              </div>

              <div className="panel chart-panel">

                {teamStats.length > 0 ? (
                  <ResponsiveContainer width="100%" height={320}>
                    <BarChart data={teamStats}>
                      <CartesianGrid
                        strokeDasharray="3 3"
                        stroke="#25344a"
                      />

                      <XAxis
                        dataKey="team"
                        stroke="#aab7ca"
                        angle={-15}
                        textAnchor="end"
                        height={70}
                        interval={0}
                        tick={{ fontSize: 10 }}
                      />

                      <YAxis stroke="#aab7ca" />

                      <Tooltip
                        contentStyle={{
                          background: "#111d30",
                          border: "1px solid #34445b",
                          borderRadius: 10
                        }}
                      />

                      <Bar
                        dataKey="matches_won"
                        name="Matches Won"
                        fill="#21d4a5"
                        radius={[6, 6, 0, 0]}
                      />
                    </BarChart>
                  </ResponsiveContainer>
                ) : (
                  <p className="empty">
                    Team statistics unavailable.
                  </p>
                )}

              </div>

              {/* TEAM STATISTICS TABLE */}
              <div className="panel table-wrap team-table">
                <h3>Team Statistics</h3>

                <table>
                  <thead>
                    <tr>
                      <th>Team</th>
                      <th>Matches</th>
                      <th>Wins</th>
                      <th>Win Rate</th>
                    </tr>
                  </thead>

                  <tbody>
                    {teamStats.map((team, index) => (
                      <tr key={index}>
                        <td>{team.team}</td>
                        <td>{team.matches_played}</td>
                        <td className="highlight">
                          {team.matches_won}
                        </td>
                        <td>{team.win_rate}%</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

            </section>

            {/* PLAYER STATISTICS */}
            <section id="players" className="section">

              <div className="section-heading">
                <div>
                  <span className="section-tag">
                    PLAYER STATISTICS
                  </span>

                  <h2>Top Performers</h2>
                </div>
              </div>

              <div className="two-columns">

                {/* BATTING */}
                <div className="panel">
                  <h3>
                    <Trophy size={18} />
                    Top Run Scorers
                  </h3>

                  <div className="table-wrap">
                    <table>
                      <thead>
                        <tr>
                          <th>#</th>
                          <th>Player</th>
                          <th>Runs</th>
                        </tr>
                      </thead>

                      <tbody>
                        {batting.slice(0, 10).map((player, index) => (
                          <tr key={index}>
                            <td>{index + 1}</td>

                            <td>
                              {player.Player || player.player}
                            </td>

                            <td className="highlight">
                              {player.Runs_Clean ?? player.Runs ?? "-"}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

                {/* BOWLING */}
                <div className="panel">
                  <h3>
                    <Target size={18} />
                    Top Wicket Takers
                  </h3>

                  <div className="table-wrap">
                    <table>
                      <thead>
                        <tr>
                          <th>#</th>
                          <th>Player</th>
                          <th>Wickets</th>
                        </tr>
                      </thead>

                      <tbody>
                        {bowling.slice(0, 10).map((player, index) => (
                          <tr key={index}>
                            <td>{index + 1}</td>

                            <td>
                              {player.Player || player.player}
                            </td>

                            <td className="highlight">
                              {player.Wkts_Clean ??
                               player.Wickets ??
                               player.Wkts ??
                               "-"}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

              </div>
            </section>

            {/* MATCH HISTORY */}
            <section id="matches" className="section">

              <div className="section-heading">
                <div>
                  <span className="section-tag">
                    MATCH HISTORY
                  </span>

                  <h2>Recent Matches</h2>
                </div>

                <Search size={20} />
              </div>

              <div className="panel table-wrap">
                <table>
                  <thead>
                    <tr>
                      <th>Date</th>
                      <th>Team 1</th>
                      <th>Team 2</th>
                      <th>Winner</th>
                      <th>Venue</th>
                    </tr>
                  </thead>

                  <tbody>
                    {matches.slice(0, 10).map((match, index) => (
                      <tr key={index}>
                        <td>{match.Date || match.date}</td>

                        <td>{match.Team1 || match.team1}</td>

                        <td>{match.Team2 || match.team2}</td>

                        <td className="highlight">
                          {match.Match_Winner ||
                           match.match_winner ||
                           "No result"}
                        </td>

                        <td>{match.Venue || match.venue}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

            </section>

            {/* AI PREDICTION */}
            <section id="prediction" className="section prediction-section">

              <div className="section-heading">
                <div>
                  <span className="section-tag">
                    MACHINE LEARNING
                  </span>

                  <h2>AI Match Predictor</h2>

                  <p>
                    Predict a match winner using pre-match information.
                  </p>
                </div>

                <div className="ai-icon">
                  <Zap size={25} />
                </div>
              </div>

              <div className="panel prediction-panel">

                <form onSubmit={handlePrediction}>

                  <div className="form-grid">

                    <FormSelect
                      label="Team 1"
                      name="Team1"
                      value={form.Team1}
                      onChange={handleChange}
                    >
                      <option value="">Select Team 1</option>

                      {teams.map((team) => (
                        <option key={team} value={team}>
                          {team}
                        </option>
                      ))}
                    </FormSelect>

                    <FormSelect
                      label="Team 2"
                      name="Team2"
                      value={form.Team2}
                      onChange={handleChange}
                    >
                      <option value="">Select Team 2</option>

                      {teams.map((team) => (
                        <option key={team} value={team}>
                          {team}
                        </option>
                      ))}
                    </FormSelect>

                    <FormSelect
                      label="Toss Winner"
                      name="Toss_Winner"
                      value={form.Toss_Winner}
                      onChange={handleChange}
                    >
                      <option value="">Select Toss Winner</option>

                      {[form.Team1, form.Team2]
                        .filter(Boolean)
                        .map((team) => (
                          <option key={team} value={team}>
                            {team}
                          </option>
                        ))}
                    </FormSelect>

                    <FormSelect
                      label="Toss Decision"
                      name="Toss_Decision"
                      value={form.Toss_Decision}
                      onChange={handleChange}
                    >
                      <option value="field">Field</option>
                      <option value="bat">Bat</option>
                    </FormSelect>

                    <FormSelect
                      label="Venue"
                      name="Venue"
                      value={form.Venue}
                      onChange={handleChange}
                    >
                      <option value="Dubai International Cricket Stadium">
                        Dubai International Cricket Stadium
                      </option>

                      <option value="National Stadium">
                        National Stadium
                      </option>

                      <option value="Gaddafi Stadium">
                        Gaddafi Stadium
                      </option>

                      <option value="Rawalpindi Cricket Stadium">
                        Rawalpindi Cricket Stadium
                      </option>

                      <option value="Multan Cricket Stadium">
                        Multan Cricket Stadium
                      </option>

                      <option value="Other">Other</option>
                    </FormSelect>

                    <FormSelect
                      label="Season"
                      name="Season"
                      value={form.Season}
                      onChange={handleChange}
                    >
                      {[
                        "2015/16", "2016/17", "2017/18",
                        "2018/19", "2019/20", "2020/21",
                        "2021", "2021/22", "2022/23",
                        "2023/24", "2025", "2026"
                      ].map((season) => (
                        <option key={season} value={season}>
                          {season}
                        </option>
                      ))}
                    </FormSelect>

                  </div>

                  <button
                    className="predict-button"
                    type="submit"
                    disabled={predicting}
                  >
                    {predicting
                      ? "Analyzing..."
                      : <><Zap size={18} /> Predict Match Winner</>
                    }
                  </button>

                </form>

                {/* PREDICTION RESULT */}
                {prediction && (
                  <div className="prediction-result">

                    <span className="section-tag">
                      PREDICTION RESULT
                    </span>

                    <h2>{prediction.predicted_winner}</h2>

                    <p>Predicted winner</p>

                    <div className="score-row">

                      <div>
                        <strong>{prediction.team1}</strong>

                        <span>
                          {prediction.team1_relative_score}%
                        </span>
                      </div>

                      <div>
                        <strong>{prediction.team2}</strong>

                        <span>
                          {prediction.team2_relative_score}%
                        </span>
                      </div>

                    </div>

                    <div className="score-track">
                      <div
                        style={{
                          width: `${prediction.team1_relative_score}%`
                        }}
                      ></div>
                    </div>

                    <small>{prediction.note}</small>

                  </div>
                )}

              </div>
            </section>

            {/* AI CHATBOT */}
            <section id="chatbot" className="section chatbot-section">

              <div className="section-heading">
                <div>
                  <span className="section-tag">
                    RETRIEVAL AUGMENTED GENERATION
                  </span>

                  <h2>CricketIQ AI Assistant</h2>

                  <p>
                    Ask questions about PSL data, team performance,
                    players, and machine learning experiments.
                  </p>
                </div>

                <div className="chat-heading-icon">
                  <MessageCircle size={25} />
                </div>
              </div>

              <div className="panel chatbot-panel">

                <div className="chatbot-header">
                  <div className="chatbot-avatar">
                    <Trophy size={20} />
                  </div>

                  <div>
                    <h3>CricketIQ AI</h3>
                    <span>
                      <span className="chat-online-dot"></span>
                      AI Assistant
                    </span>
                  </div>
                </div>

                <div className="chat-messages">
                  {chatMessages.map((message, index) => (
                    <div
                      key={index}
                      className={`chat-message ${
                        message.role === "user"
                          ? "user-message"
                          : "assistant-message"
                      }`}
                    >
                      <div className="message-avatar">
                        {message.role === "user" ? (
                          <Users size={16} />
                        ) : (
                          <MessageCircle size={16} />
                        )}
                      </div>

                      <div className="message-content">
                        <span className="message-role">
                          {message.role === "user"
                            ? "You"
                            : "CricketIQ AI"}
                        </span>

                        <p>{message.content}</p>

                        {message.sources?.length > 0 && (
                          <div className="chat-sources">
                            <strong>Sources:</strong>

                            <div className="source-list">
                              {[...new Set(message.sources)].map(
                                (source, sourceIndex) => (
                                  <span key={sourceIndex}>
                                    {source}
                                  </span>
                                )
                              )}
                            </div>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}

                  {chatLoading && (
                    <div className="chat-message assistant-message">
                      <div className="message-avatar">
                        <MessageCircle size={16} />
                      </div>

                      <div className="message-content">
                        <span className="message-role">
                          CricketIQ AI
                        </span>

                        <p className="typing-indicator">
                          Thinking and searching knowledge base...
                        </p>
                      </div>
                    </div>
                  )}
                </div>

                <form
                  className="chat-input-area"
                  onSubmit={handleChatSubmit}
                >
                  <input
                    type="text"
                    value={chatInput}
                    onChange={(e) => setChatInput(e.target.value)}
                    placeholder="Ask something about PSL..."
                    disabled={chatLoading}
                    aria-label="Ask CricketIQ AI a question"
                  />

                  <button
                    type="submit"
                    disabled={!chatInput.trim() || chatLoading}
                    aria-label="Send message"
                  >
                    <Send size={18} />
                    <span>Send</span>
                  </button>
                </form>

                <p className="chat-disclaimer">
                  CricketIQ AI answers using the project's available
                  knowledge documents. Verify important statistics
                  with the original data.
                </p>

              </div>
            </section>

          </>
        )}

        <footer>
          <strong>CricketIQ</strong>

          <span>
            PSL Cricket Performance & Match Intelligence
          </span>

          <span>
            Academic Project | Machine Learning + Data Analytics
          </span>
        </footer>

      </main>
    </div>
  );
}


// STATISTICS CARD
function StatCard({ icon, title, value, subtitle }) {
  return (
    <div className="stat-card">

      <div className="stat-icon">
        {icon}
      </div>

      <span>{title}</span>

      <h2>{value}</h2>

      <small>{subtitle}</small>

    </div>
  );
}


// FORM SELECT
function FormSelect({ label, name, value, onChange, children }) {
  return (
    <label className="form-field">

      <span>{label}</span>

      <select
        name={name}
        value={value}
        onChange={onChange}
      >
        {children}
      </select>

    </label>
  );
}

export default App;
