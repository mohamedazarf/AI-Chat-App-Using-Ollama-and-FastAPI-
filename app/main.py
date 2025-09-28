from fastapi import FastAPI
from pydantic import BaseModel
from app.chat import ask_ollama

app = FastAPI(title="Ollama Chatbot API")
from app.database import init_db

init_db()

class Message(BaseModel):
    text: str

@app.post("/chat")
def chat(message: Message):
    reply = ask_ollama(message.text)
    return {"reply": reply}

@app.get("/")
def root():
    return {"message": "Chatbot API running"}
