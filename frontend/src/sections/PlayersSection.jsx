import { Target, Trophy } from "lucide-react";

import PlayerTable from "../components/PlayerTable";
import SectionHeading from "../components/SectionHeading";

export default function PlayersSection({ batting, bowling }) {
  return (
    <section id="players" className="section">
      <SectionHeading
        tag="Player statistics"
        title="Top Performers"
        aside={<span className="record-label">Records 2016–2026</span>}
      />

      <div className="two-columns">
        <PlayerTable
          icon={<Trophy size={18} />}
          title="Top Run Scorers"
          players={batting}
          valueLabel="Runs"
          valueKey="Runs_Clean"
        />

        <PlayerTable
          icon={<Target size={18} />}
          title="Top Wicket Takers"
          players={bowling}
          valueLabel="Wickets"
          valueKey="Wkts_Clean"
        />
      </div>
    </section>
  );
}
