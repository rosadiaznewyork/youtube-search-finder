const AVATAR_COLORS = ["#e57373", "#ba68c8", "#64b5f6", "#4db6ac", "#ffb74d", "#a1887f", "#90a4ae", "#f06292"];

export function trimZero(n) {
  return n.toFixed(1).replace(/\.0$/, "");
}

export function formatSubs(n) {
  if (n >= 1_000_000) return trimZero(n / 1_000_000) + "M subscribers";
  if (n >= 1_000) return trimZero(n / 1_000) + "K subscribers";
  return `${n} subscribers`;
}

export function colorFor(name) {
  let hash = 0;
  for (let i = 0; i < name.length; i++) hash = name.charCodeAt(i) + ((hash << 5) - hash);
  return AVATAR_COLORS[Math.abs(hash) % AVATAR_COLORS.length];
}

export function videoIdFrom(url) {
  if (!url) return null;
  try {
    const parsed = new URL(url);
    return parsed.searchParams.get("v");
  } catch {
    return null;
  }
}

let debounceTimer;
export function debounced(fn, delay = 250) {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(fn, delay);
}
