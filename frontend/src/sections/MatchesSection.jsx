import { useState } from "react";
import { ChevronLeft, ChevronRight } from "lucide-react";

import SectionHeading from "../components/SectionHeading";
import { formatDate } from "../utils/format";

const PAGE_SIZE = 10;

export default function MatchesSection({ matches }) {
  const [page, setPage] = useState(0);

  const pageCount = Math.max(1, Math.ceil(matches.length / PAGE_SIZE));
  const start = page * PAGE_SIZE;
  const visible = matches.slice(start, start + PAGE_SIZE);

  return (
    <section id="matches" className="section">
      <SectionHeading
        tag="Match history"
        title="Recent Matches"
        aside={<span className="record-label">{matches.length} matches</span>}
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
            {visible.map((match) => (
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

      {pageCount > 1 && (
        <nav className="pagination" aria-label="Match pages">
          <span aria-live="polite">
            {start + 1}–{start + visible.length} of {matches.length}
          </span>

          <button type="button" onClick={() => setPage(page - 1)} disabled={page === 0}>
            <ChevronLeft size={15} />
            Previous
          </button>

          <button type="button" onClick={() => setPage(page + 1)} disabled={page >= pageCount - 1}>
            Next
            <ChevronRight size={15} />
          </button>
        </nav>
      )}
    </section>
  );
}
