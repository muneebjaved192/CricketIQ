import { formatNumber, splitPlayer } from "../utils/format";

export default function PlayerTable({ icon, title, players, valueLabel, valueKey }) {
  const max = Math.max(1, ...players.map((player) => Number(player[valueKey]) || 0));

  return (
    <div className="panel">
      <h3>
        {icon}
        {title}
      </h3>

      <div className="table-wrap">
        <table className="player-table">
          <thead>
            <tr>
              <th>#</th>
              <th>Player</th>
              <th className="num">{valueLabel}</th>
            </tr>
          </thead>

          <tbody>
            {players.map((player, index) => {
              const { name, teams } = splitPlayer(player.Player);

              return (
                <tr key={player.Player}>
                  <td>
                    <span className={index < 3 ? "rank top" : "rank"}>{index + 1}</span>
                  </td>
                  <td>
                    <span className="player-name">{name}</span>
                    <span className="player-teams">{teams}</span>
                  </td>
                  <td className="num value-cell">
                    <span className="strong">{formatNumber(player[valueKey])}</span>
                    <span className="meter">
                      <span style={{ width: `${(Number(player[valueKey]) / max) * 100}%` }}></span>
                    </span>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
