# server.py
# Minimal chatbot backend with rule-based intents + an LLM hook (optional)


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os


app = FastAPI(title="Minimal Chatbot")
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)


# ------------------------------
# Models
# ------------------------------
class ChatRequest(BaseModel):
message: str
session_id: Optional[str] = None


class ChatResponse(BaseModel):
reply: str
intent: str


# ------------------------------
# System policy / guardrails
# ------------------------------
SYSTEM_POLICY = (
"You are a helpful, concise customer support assistant. "
"Never claim to be a human. Avoid collecting personal data unless the user offers it "
"and it's strictly necessary to help. If the user asks off-topic questions, gently steer "
"back to supported topics. Keep answers short by default."
)


SUPPORTED_TOPICS = [
"pricing", "plans", "hours", "contact", "troubleshooting", "features", "onboarding"
]


# ------------------------------
# Intent rules (very simple keyword checks)
# ------------------------------
INTENTS = [
{
"name": "greeting",
"triggers": ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"],
"reply": "Hey there! How can I help today? (pricing, hours, features, onboarding)"
},
{
"name": "hours",
"triggers": ["hour", "open", "close", "opening", "closing"],
"reply": "Our support hours are Mon–Fri, 9–5 PT. Need help outside that? I can log a ticket."
},
{
"name": "pricing",
"triggers": ["price", "pricing", "plan", "plans", "cost"],
"reply": "We offer Starter, Pro, and Team plans. Want a quick summary or a link to the pricing page?"
},
{
"name": "handoff",
"triggers": ["agent", "human", "representative", "someone", "email", "phone"],
"reply": "I can hand this off to a human teammate. Want me to open a support ticket with your issue?"
},
{
"name": "goodbye",
"triggers": ["bye", "goodbye", "cya", "see you", "thanks", "thank you"],
"reply": "Anytime! If you need more help later, just say hi."
},
]
# Run with: uvicorn server:app --reload --port 8000
