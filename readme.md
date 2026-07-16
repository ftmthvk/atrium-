# Atrium Smart Assistant

An interactive web app that analyzes real-time atrium conditions and provides smart recommendations for students and visitors.

---

## Features

- 🌡 Displays temperature data
- 🔊 Shows noise level (low / medium / high)
- 💡 Detects lighting conditions
- 🎉 Displays live events (if available)
- 🧠 Gives smart recommendations based on environment
- 🌙 Dark mode toggle
- 🔄 Auto-refresh every 5 seconds

---

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** FastAPI (Python)
- **API:** REST (`/atrium-status`)

---

## ⚙️ How It Works

1. The frontend sends a request to the backend:

2. The backend returns JSON data:

```json
{
  "temperature": 23,
  "noise": "medium",
  "light": "low",
  "recommendation": "Live from Telegram",
  "category": "study"
}
```
