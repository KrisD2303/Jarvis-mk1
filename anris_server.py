import os
import secrets
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="ANRIS MK-I")
client = OpenAI()

class Message(BaseModel):
    message: str

@app.get("/")
def status():
    return {"system": "ANRIS", "status": "ONLINE"}

@app.post("/chat")
def chat(data: Message, authorization: str = Header(default="")):
    token = os.environ.get("ANRIS_TOKEN")
    if not token or not secrets.compare_digest(
        authorization, "Bearer " + token
    ):
        raise HTTPException(status_code=401, detail="Unauthorized")

    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=(
            "You are ANRIS, an advanced personal AI assistant. "
            "Be intelligent, professional, concise and helpful. "
            "Your creator is Kris. "
            "Never claim access to devices you cannot control."
        ),
        input=data.message,
        max_output_tokens=500
    )

    return {"response": response.output_text}
