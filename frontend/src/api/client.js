import axios from "axios";

const http = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000",
  timeout: 60000
});

const get = async (path) => (await http.get(path)).data;
const post = async (path, body) => (await http.post(path, body)).data;

export async function fetchDashboard() {
  const [teams, teamStats, batting, bowling, matches] = await Promise.all([
    get("/teams"),
    get("/team-stats"),
    get("/top-run-scorers"),
    get("/top-wicket-takers"),
    get("/matches?limit=1000")
  ]);

  return {
    teams: teams.teams,
    teamStats: teamStats.team_statistics,
    batting: batting.top_run_scorers,
    bowling: bowling.top_wicket_takers,
    matches: matches.matches,
    totalMatches: matches.total_matches
  };
}

export const predictMatch = (form) => post("/predict", form);

export const askAssistant = (question) => post("/chat", { question });

export const getErrorMessage = (error, fallback) => {
  const detail = error.response?.data?.detail;
  return typeof detail === "string" ? detail : fallback;
};
