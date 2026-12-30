import SectionHeading from "../components/SectionHeading";
import { formatDate } from "../utils/format";

export default function MatchesSection({ matches }) {
  return (
    <section id="matches" className="section">
      <SectionHeading
        tag="Match history"
        title="Recent Matches"
        aside={<span className="record-label">Latest {matches.length}</span>}
      />

      <div className="panel table-wrap flush">
        <table className="match-table">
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
            {matches.map((match) => (
              <tr key={match.Match_ID}>
                <td className="nowrap">{formatDate(match.Date)}</td>
                <td>{match.Team1}</td>
                <td>{match.Team2}</td>
                <td>
                  <span className={match.Match_Winner ? "winner" : "winner none"}>
                    {match.Match_Winner || "No result"}
                  </span>
                </td>
                <td className="muted">{match.Venue}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
