import { buildChannelRow, buildVideoCard } from "./cards.js";
import {
  clearFiltersBtn,
  emptyStateEl,
  maxSubsInput,
  minSubsInput,
  resultCountEl,
  resultsEl,
  searchBtn,
  searchInput,
  subsChip,
  subsPopover,
  viewToggle,
} from "./dom.js";
import { debounced } from "./format.js";
import { state } from "./state.js";

function buildQuery() {
  const params = new URLSearchParams();
  const q = searchInput.value.trim();
  if (q) params.set("q", q);
  if (minSubsInput.value) params.set("min_subs", minSubsInput.value);
  if (maxSubsInput.value) params.set("max_subs", maxSubsInput.value);
  return params.toString();
}

export async function runSearch() {
  const qs = buildQuery();
  resultsEl.innerHTML = "";
  resultsEl.appendChild(emptyStateEl);
  emptyStateEl.textContent = "Loading leads…";
  emptyStateEl.style.display = "block";

  const res = await fetch(`/api/leads?${qs}`);
  state.currentLeads = await res.json();
  render();
}

export function render() {
  resultsEl.classList.toggle("videos-view", state.viewMode === "videos");
  resultsEl.innerHTML = "";
  resultCountEl.textContent = state.currentLeads.length
    ? `${state.currentLeads.length} result${state.currentLeads.length === 1 ? "" : "s"}`
    : "";

  if (!state.currentLeads.length) {
    resultsEl.appendChild(emptyStateEl);
    emptyStateEl.textContent = state.liveRunActive
      ? "Live search still running — this list only shows leads already collected. New matches (if any) will appear here automatically once it finishes."
      : "No leads match your search.";
    emptyStateEl.style.display = "block";
    return;
  }

  for (const lead of state.currentLeads) {
    resultsEl.appendChild(state.viewMode === "videos" ? buildVideoCard(lead) : buildChannelRow(lead));
  }
}

export function setViewMode(mode) {
  state.viewMode = mode;
  localStorage.setItem("leadsFinderView", mode);
  for (const btn of viewToggle.querySelectorAll(".view-btn")) {
    btn.classList.toggle("active", btn.dataset.view === mode);
  }
  render();
}

export function initSearchControls() {
  viewToggle.addEventListener("click", (e) => {
    const btn = e.target.closest(".view-btn");
    if (btn) setViewMode(btn.dataset.view);
  });

  searchInput.addEventListener("input", () => debounced(runSearch));
  searchInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") runSearch();
  });
  searchBtn.addEventListener("click", runSearch);

  minSubsInput.addEventListener("input", () => debounced(runSearch));
  maxSubsInput.addEventListener("input", () => debounced(runSearch));

  subsChip.addEventListener("click", (e) => {
    subsPopover.classList.toggle("open");
    e.stopPropagation();
  });
  document.addEventListener("click", () => subsPopover.classList.remove("open"));
  subsPopover.addEventListener("click", (e) => e.stopPropagation());

  clearFiltersBtn.addEventListener("click", () => {
    searchInput.value = "";
    minSubsInput.value = "";
    maxSubsInput.value = "";
    runSearch();
  });
}
