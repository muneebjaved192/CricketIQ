export default function PlayerTable({ icon, title, players, valueLabel, valueKey }) {
  return (
    <div className="panel">
      <h3>
        {icon}
        {title}
      </h3>

      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Player</th>
              <th>{valueLabel}</th>
            </tr>
          </thead>

          <tbody>
            {players.map((player, index) => (
              <tr key={player.Player}>
                <td>{index + 1}</td>
                <td>{player.Player}</td>
                <td className="highlight">{player[valueKey]}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
