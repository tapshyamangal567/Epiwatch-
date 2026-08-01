const BASE = "http://127.0.0.1:8000";

export const api = {
  globalStats: () => 
    fetch(`${BASE}/api/stats/`).then(r => r.json()),
    .catch(err => console.error(err))