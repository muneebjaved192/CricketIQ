import { Search } from "lucide-react";

import SectionHeading from "../components/SectionHeading";

export default function MatchesSection({ matches }) {
  return (
    <section id="matches" className="section">
      <SectionHeading tag="MATCH HISTORY" title="Recent Matches" aside={<Search size={20} />} />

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
            {matches.map((match) => (
              <tr key={match.Match_ID}>
                <td>{match.Date}</td>
                <td>{match.Team1}</td>
                <td>{match.Team2}</td>
                <td className="highlight">{match.Match_Winner || "No result"}</td>
                <td>{match.Venue}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
