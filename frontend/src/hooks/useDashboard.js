import { useEffect, useState } from "react";

import { fetchDashboard } from "../api/client";

const EMPTY = {
  teams: [],
  teamStats: [],
  batting: [],
  bowling: [],
  matches: [],
  totalMatches: 0
};

export function useDashboard() {
  const [data, setData] = useState(EMPTY);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function load() {
      try {
        setData(await fetchDashboard());
        setError("");
      } catch (err) {
        console.error("Dashboard API Error:", err);
        setError("Dashboard data could not be loaded. Please check that the backend is running.");
      } finally {
        setLoading(false);
      }
    }

    load();
  }, []);

  return { data, loading, error };
}
