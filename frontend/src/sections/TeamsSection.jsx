import {
  Bar, BarChart, CartesianGrid, LabelList, ResponsiveContainer, Tooltip, XAxis, YAxis
} from "recharts";

import SectionHeading from "../components/SectionHeading";

const AXIS_TICK = { fill: "var(--text-muted)", fontSize: 11 };

const TOOLTIP_STYLE = {
  background: "var(--surface-raised)",
  border: "1px solid var(--border-strong)",
  borderRadius: 8,
  fontSize: 12
};

export default function TeamsSection({ teamStats }) {
  const ranked = [...teamStats].sort((a, b) => b.matches_won - a.matches_won);

  return (
    <section id="teams" className="section">
      <SectionHeading
        tag="Team analytics"
        title="Team Performance"
        aside={<span className="record-label">Historical Data</span>}
      />

      <div className="team-grid">
        <div className="panel chart-panel">
          <h3>Matches won</h3>

          {ranked.length > 0 ? (
            <ResponsiveContainer width="100%" height={340}>
              <BarChart data={ranked} layout="vertical" margin={{ top: 0, right: 34, bottom: 0, left: 0 }}>
                <CartesianGrid horizontal={false} stroke="var(--border)" />
                <XAxis type="number" tick={AXIS_TICK} tickLine={false} axisLine={false} />

                <YAxis
                  type="category"
                  dataKey="team"
                  width={124}
                  tick={AXIS_TICK}
                  tickLine={false}
                  axisLine={{ stroke: "var(--border-strong)" }}
                  interval={0}
                />

                <Tooltip
                  contentStyle={TOOLTIP_STYLE}
                  itemStyle={{ color: "var(--text)" }}
                  labelStyle={{ color: "var(--text-muted)" }}
                  cursor={{ fill: "var(--hover)", stroke: "none" }}
                />

                <Bar
                  dataKey="matches_won"
                  name="Matches Won"
                  fill="var(--accent)"
                  barSize={18}
                  radius={[0, 4, 4, 0]}
                >
                  <LabelList dataKey="matches_won" position="right" fill="var(--text)" fontSize={11} />
                </Bar>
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
                <th className="num">Matches</th>
                <th className="num">Wins</th>
                <th>Win Rate</th>
              </tr>
            </thead>

            <tbody>
              {teamStats.map((team) => (
                <tr key={team.team}>
                  <td className="strong">{team.team}</td>
                  <td className="num">{team.matches_played}</td>
                  <td className="num">{team.matches_won}</td>
                  <td>
                    <div className="meter-cell">
                      <span className="meter">
                        <span style={{ width: `${team.win_rate}%` }}></span>
                      </span>
                      {team.win_rate}%
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
