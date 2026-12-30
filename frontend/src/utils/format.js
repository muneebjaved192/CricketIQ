const dateFormat = new Intl.DateTimeFormat("en-GB", {
  day: "2-digit",
  month: "short",
  year: "numeric",
  timeZone: "UTC"
});

export function formatDate(value) {
  try {
    return dateFormat.format(new Date(value));
  } catch {
    return value;
  }
}

export const formatNumber = (value) => Number(value ?? 0).toLocaleString("en-US");

export function splitPlayer(player = "") {
  const match = player.match(/^(.*?)\s*\((.*)\)$/);
  return match ? { name: match[1], teams: match[2].split("/").join(" · ") } : { name: player, teams: "" };
}
