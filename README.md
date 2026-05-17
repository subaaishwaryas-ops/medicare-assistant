# 🏥 MediCare Assistant — Healthcare Customer Care Bot
### FAIC 2026 · AI Hackathon · Customer Care Bot Track

> An intelligent, empathetic AI-powered customer care bot for HealthPlus Multi-Specialty Clinic — built to resolve patient queries, manage appointments, guide symptom triage, and escalate emergencies in real-time.

---

## 🎯 Problem Statement

Patients calling clinics face long hold times, inconsistent responses, and zero support outside working hours. **MediCare Assistant** solves this by providing instant, accurate, and empathetic 24/7 support — from appointment booking to emergency escalation.

---

## 🚀 Live Demo

> Run locally (see setup below) · Demo video: [Loom Link Here]

---

## 🧠 Architecture

```
┌─────────────────────────────────────────────────┐
│              Patient (Browser UI)               │
│         HTML/CSS/JS Single-Page Chat App        │
└──────────────────────┬──────────────────────────┘
                       │ HTTP POST /chat
┌──────────────────────▼──────────────────────────┐
│            FastAPI Backend (Python)             │
│  • Intent Detection (rule-based classifier)    │
│  • Conversation History Management             │
│  • System Prompt Engineering                   │
└──────────────────────┬──────────────────────────┘
                       │ Anthropic SDK
┌──────────────────────▼──────────────────────────┐
│         Claude claude-sonnet-4-20250514 (LLM)           │
│  • Healthcare domain-tuned system prompt       │
│  • Multi-turn conversation context             │
│  • Safe, empathetic response generation        │
└─────────────────────────────────────────────────┘
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 📅 **Appointment Management** | Book, reschedule, cancel appointments with department routing |
| 🩺 **Symptom Guidance** | General FAQ-based triage with department recommendations |
| 🏥 **Clinic Information** | Timings, location, departments, insurance, fees |
| 📋 **Records & Prescriptions** | Guide on report collection and prescription refills |
| 🚨 **Emergency Escalation** | Immediate helpline routing for urgent cases |
| 📊 **Intent Detection** | Auto-classifies query type (appointment / symptom / emergency / etc.) |
| 💬 **Multi-turn Memory** | Full conversation context maintained per session |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.11, FastAPI, Uvicorn |
| **AI Engine** | Anthropic Claude claude-sonnet-4-20250514 (via API) |
| **Frontend** | Vanilla HTML5, CSS3, JavaScript (no framework) |
| **Fonts** | DM Serif Display + DM Sans (Google Fonts) |
| **Deployment** | Localhost / any cloud VM with Python |

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/medicare-assistant.git
cd medicare-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your Anthropic API key
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

### 4. Run the server
```bash
uvicorn main:app --reload --port 8000
```

### 5. Open in browser
```
http://localhost:8000
```

---

## 📁 Project Structure

```
medicare-assistant/
├── main.py               # FastAPI backend + API routes
├── requirements.txt      # Python dependencies
├── static/
│   └── index.html        # Full chat UI (single file)
└── README.md
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves the chat UI |
| `POST` | `/chat` | Main conversation endpoint |
| `GET` | `/health` | Health check |
| `GET` | `/departments` | List all departments with wait times |

### POST /chat — Request
```json
{
  "messages": [
    { "role": "user", "content": "I want to book an appointment" }
  ]
}
```

### POST /chat — Response
```json
{
  "reply": "I'd be happy to help you book an appointment! Could you please share...",
  "intent": "appointment"
}
```

---

## 🏆 Evaluation Alignment

| Criterion | How This Project Addresses It |
|---|---|
| **Model Innovation (30%)** | Custom healthcare system prompt with domain grounding, intent classifier, emergency detection |
| **Real-World Applicability (25%)** | Directly solves patient support bottleneck in clinics; production-ready architecture |
| **Technical Architecture (25%)** | Clean FastAPI + Claude API separation; modular, well-documented code on GitHub |
| **Documentation Clarity (20%)** | This README + inline code comments + Loom demo |

---

## 🔮 Future Enhancements

- [ ] MongoDB integration for appointment persistence
- [ ] WhatsApp / Telegram bot deployment via Twilio
- [ ] Doctor availability calendar sync
- [ ] Multilingual support (Tamil, Hindi)
- [ ] Voice interface (Web Speech API)

---

## 👩‍💻 Author

**Suba Aishwarya S** · BE ECE · Chennai Institute of Technology  
GitHub: [@subaaishwaryas-ops](https://github.com/subaaishwaryas-ops)

---

## 📄 License

MIT License — free to use, modify, and distribute.
