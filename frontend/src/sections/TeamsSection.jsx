import {
  Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis
} from "recharts";

import SectionHeading from "../components/SectionHeading";

const TOOLTIP_STYLE = {
  background: "#111d30",
  border: "1px solid #34445b",
  borderRadius: 10
};

export default function TeamsSection({ teamStats }) {
  return (
    <section id="teams" className="section">
      <SectionHeading
        tag="TEAM ANALYTICS"
        title="Team Performance"
        aside={<span className="record-label">Historical Data</span>}
      />

      <div className="panel chart-panel">
        {teamStats.length > 0 ? (
          <ResponsiveContainer width="100%" height={320}>
            <BarChart data={teamStats}>
              <CartesianGrid strokeDasharray="3 3" stroke="#25344a" />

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
              <Tooltip contentStyle={TOOLTIP_STYLE} />

              <Bar dataKey="matches_won" name="Matches Won" fill="#21d4a5" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        ) : (
          <p className="empty">Team statistics unavailable.</p>
        )}
      </div>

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
            {teamStats.map((team) => (
              <tr key={team.team}>
                <td>{team.team}</td>
                <td>{team.matches_played}</td>
                <td className="highlight">{team.matches_won}</td>
                <td>{team.win_rate}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
