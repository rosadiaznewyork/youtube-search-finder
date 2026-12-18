import { runBanner, runBannerText, runLiveBtn, searchInput } from "./dom.js";
import { render, runSearch } from "./search.js";
import { state } from "./state.js";

let pollTimer = null;

function showBanner(text, isError = false) {
  runBannerText.textContent = text;
  runBanner.hidden = false;
  runBanner.classList.toggle("error", isError);
}

function hideBanner() {
  runBanner.hidden = true;
}

function describeFunnel(funnel) {
  if (!funnel || !Object.keys(funnel).length) return "starting…";
  return `${funnel.queries || 0} quer${funnel.queries === 1 ? "y" : "ies"} run, `
    + `${funnel.channels || 0} channel(s) checked, ${funnel.qualified || 0} qualified, `
    + `${funnel.with_email || 0} with email so far`;
}

async function pollRun(runId) {
  const res = await fetch(`/api/run/${runId}`);
  const data = await res.json();

  if (data.status === "running") {
    showBanner(`Running live search… ${describeFunnel(data.funnel)}`);
    pollTimer = setTimeout(() => pollRun(runId), 2000);
    return;
  }

  clearTimeout(pollTimer);
  runLiveBtn.disabled = false;
  runLiveBtn.textContent = "Run live search";
  state.liveRunActive = false;

  if (data.status === "error") {
    showBanner(`Live search failed: ${data.error}`, true);
    render();
    return;
  }

  showBanner(`Live search finished — ${describeFunnel(data.funnel)}. Results refreshed below.`);
  setTimeout(hideBanner, 6000);
  runSearch();
}

async function startLiveRun() {
  const query = searchInput.value.trim();
  if (!query) {
    showBanner("Type a search phrase first — it's used as the video-title phrase to search for.", true);
    return;
  }

  runLiveBtn.disabled = true;
  runLiveBtn.textContent = "Running…";
  state.liveRunActive = true;
  render();
  showBanner(`Starting live search for "${query}"…`);

  const res = await fetch("/api/run", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query }),
  });

  if (!res.ok) {
    const data = await res.json().catch(() => ({}));
    showBanner(`Could not start live search: ${data.error || res.statusText}`, true);
    runLiveBtn.disabled = false;
    runLiveBtn.textContent = "Run live search";
    state.liveRunActive = false;
    render();
    return;
  }

  const { run_id } = await res.json();
  pollRun(run_id);
}

export function initLiveRun() {
  runLiveBtn.addEventListener("click", startLiveRun);
}
