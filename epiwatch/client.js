const BASE = "http://127.0.0.1:8000";

function handleResponse(r) {
  if (!r.ok) throw new Error(`API error: ${r.status}`);
  return r.json();
}

export const api = {
  globalStats: () => 
    fetch(`${BASE}/api/stats/`).then(handleResponse),
  
  predictCases: () => 
    fetch(`${BASE}/api/predict/cases`).then(handleResponse),
  
  hotspots: () => 
    fetch(`${BASE}/api/hotspots/`).then(handleResponse),
  
  riskMap: () => 
    fetch(`${BASE}/api/risk_map/`).then(handleResponse),

  mobility: () => 
    fetch(`${BASE}/api/mobility/`).then(handleResponse),
};