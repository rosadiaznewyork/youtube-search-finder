export const state = {
  viewMode: localStorage.getItem("leadsFinderView") || "videos",
  currentLeads: [],
  liveRunActive: false,
};
