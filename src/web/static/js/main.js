import { initLiveRun } from "./liveRun.js";
import { initSearchControls, runSearch, setViewMode } from "./search.js";
import { state } from "./state.js";

initSearchControls();
initLiveRun();
setViewMode(state.viewMode);
runSearch();
