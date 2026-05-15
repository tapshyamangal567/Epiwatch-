# 🔌 API Reference

Base URL: `http://127.0.0.1:8000`
Swagger UI: `http://127.0.0.1:8000/docs`

## Endpoints

### Case Forecasting
GET /api/predict/cases

Returns 7-day global case forecast.

GET /api/predict/cases?country=India

Returns forecast for a specific country.

Response:
{
  "country": "India",
  "forecast": [...],
  "confidence_upper": [...],
  "confidence_lower": [...]
}

---

### Transmission Rate
POST /api/predict/r0

Calculates real-time R0 transmission rate.

Request body:
{
  "mobility_index": 0.7,
  "vaccination_rate": 0.6,
  "population_density": 400
}

Response:
{
  "r0": 1.3,
  "status": "spreading"
}

---

### Hotspot Detection
GET /api/hotspots/

Returns top 10 highest risk regions.

Response:
{
  "hotspots": [
    {
      "region": "Southeast Asia",
      "risk_level": "High",
      "confidence": 0.91
    }
  ]
}

---

### AI Chatbot
POST /api/chat

Query the NLP chatbot for epidemiological data.

Request body:
{
  "message": "What is the current R0 in India?"
}

Response:
{
  "reply": "The current R0 in India is estimated at 1.2..."
}