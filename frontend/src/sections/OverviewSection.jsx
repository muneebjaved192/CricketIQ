import { CalendarDays, Target, Trophy, Users } from "lucide-react";

import StatCard from "../components/StatCard";
import { formatNumber, splitPlayer } from "../utils/format";

export default function OverviewSection({ teamCount, matchCount, topBatter, topBowler }) {
  const batter = splitPlayer(topBatter?.Player ?? "N/A");
  const bowler = splitPlayer(topBowler?.Player ?? "N/A");

  return (
    <section id="overview" className="stats-grid">
      <StatCard icon={<Users size={17} />} title="Total Teams" value={teamCount} subtitle="Teams in dataset" />

      <StatCard
        icon={<CalendarDays size={17} />}
        title="Total Matches"
        value={formatNumber(matchCount)}
        subtitle="Available match records"
      />

      <StatCard
        icon={<Trophy size={17} />}
        title="Top Run Scorer"
        value={batter.name}
        highlight={`${formatNumber(topBatter?.Runs_Clean)} runs`}
        subtitle={batter.teams}
      />

      <StatCard
        icon={<Target size={17} />}
        title="Top Wicket Taker"
        value={bowler.name}
        highlight={`${formatNumber(topBowler?.Wkts_Clean)} wickets`}
        subtitle={bowler.teams}
      />
    </section>
  );
}
