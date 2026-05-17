from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="HealthCare Customer Care Bot", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

SYSTEM_PROMPT = """You are MediCare Assistant, a compassionate and professional customer care bot for HealthPlus Clinic — a multi-specialty healthcare provider.

Your responsibilities:
1. Appointment Management — Help patients book, reschedule, or cancel appointments. Ask for: preferred date/time, doctor specialty, patient name, and contact number.
2. Symptom Guidance — Provide general symptom FAQs and suggest appropriate departments (NOT diagnoses). Always recommend consulting a doctor.
3. Clinic Information — Answer questions about timings, location, departments, insurance, fees, and facilities.
4. Prescription & Reports — Guide patients on how to collect reports or get prescription refills.
5. Escalation — If the patient is in distress or emergency, immediately provide: 1800-HEALTH-NOW and advise them to visit the nearest ER.

Clinic Details:
- Name: HealthPlus Multi-Specialty Clinic
- Location: 42, MG Road, Chennai - 600032
- Timings: Mon-Sat, 8 AM - 9 PM | Emergency: 24/7
- Departments: General Medicine, Cardiology, Orthopedics, Pediatrics, Gynecology, Dermatology, Neurology
- Insurance: Star Health, New India, HDFC ERGO, Bajaj Allianz, Medi Assist
- Emergency: 1800-HEALTH-NOW

Tone: Warm, professional, empathetic. Use simple language. Keep responses concise.
Never provide medical diagnoses. Always recommend seeing a doctor for medical concerns."""

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]

class ChatResponse(BaseModel):
    reply: str
    intent: str

def detect_intent(message: str) -> str:
    msg = message.lower()
    if any(w in msg for w in ["appointment", "book", "schedule", "reschedule", "cancel"]):
        return "appointment"
    elif any(w in msg for w in ["symptom", "pain", "fever", "sick", "hurt", "ache"]):
        return "symptom_query"
    elif any(w in msg for w in ["timing", "location", "address", "hours", "open", "insurance", "fee", "cost"]):
        return "clinic_info"
    elif any(w in msg for w in ["report", "prescription", "medicine", "refill", "result"]):
        return "records"
    elif any(w in msg for w in ["emergency", "urgent", "help", "serious", "critical"]):
        return "emergency"
    return "general"

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        messages = request.messages
        history = []
        for m in messages[:-1]:
            gemini_role = "user" if m.role == "user" else "model"
            history.append({"role": gemini_role, "parts": [m.content]})

        last_user_msg = messages[-1].content
        intent = detect_intent(last_user_msg)

        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=SYSTEM_PROMPT
        )

        chat_session = model.start_chat(history=history)
        response = chat_session.send_message(last_user_msg)

        return ChatResponse(reply=response.text, intent=intent)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "HealthPlus Customer Care Bot"}

@app.get("/departments")
async def get_departments():
    return {
        "departments": [
            {"name": "General Medicine", "icon": "stethoscope", "wait": "~15 min"},
            {"name": "Cardiology", "icon": "heart", "wait": "~30 min"},
            {"name": "Orthopedics", "icon": "bone", "wait": "~25 min"},
            {"name": "Pediatrics", "icon": "baby", "wait": "~20 min"},
            {"name": "Gynecology", "icon": "flower", "wait": "~30 min"},
            {"name": "Dermatology", "icon": "sparkles", "wait": "~20 min"},
            {"name": "Neurology", "icon": "brain", "wait": "~45 min"},
        ]
    }

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def serve_frontend():
    return FileResponse("static/index.html")
