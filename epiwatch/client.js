const BASE = "http://127.0.0.1:8000";

export const api = {
  globalStats: () => 
    fetch(`${BASE}/api/stats/`).then(r => r.json()),
.catch(err => console.error(err))
  
  predictCases: () => 
    fetch(`${BASE}/api/predict/cases`).then(r => r.json()),
.catch(err => console.error(err))
  
  hotspots: () => 
    fetch(`${BASE}/api/hotspots/`).then(r => r.json()),
.catch(err => console.error(err))
  
  riskMap: () => 
    fetch(`${BASE}/api/risk_map/`).then(r => r.json()),
.catch(err => console.error(err))

  mobility: () => 
    fetch(`${BASE}/api/mobility/`).then(r => r.json()),
.catch(err => console.error(err))
};