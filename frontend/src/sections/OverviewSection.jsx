import { CalendarDays, Target, Trophy, Users } from "lucide-react";

import StatCard from "../components/StatCard";

export default function OverviewSection({ teamCount, matchCount, topBatter, topBowler }) {
  return (
    <section id="overview" className="stats-grid">
      <StatCard icon={<Users />} title="Total Teams" value={teamCount} subtitle="Teams in dataset" />

      <StatCard
        icon={<CalendarDays />}
        title="Total Matches"
        value={matchCount}
        subtitle="Available match records"
      />

      <StatCard
        icon={<Trophy />}
        title="Top Run Scorer"
        value={topBatter?.Player ?? "N/A"}
        subtitle={`${topBatter?.Runs_Clean ?? 0} runs`}
      />

      <StatCard
        icon={<Target />}
        title="Top Wicket Taker"
        value={topBowler?.Player ?? "N/A"}
        subtitle={`${topBowler?.Wkts_Clean ?? 0} wickets`}
      />
    </section>
  );
}
