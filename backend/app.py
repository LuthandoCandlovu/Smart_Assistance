from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from nlp_engine import process_command, get_proactive_suggestion

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VoiceCommand(BaseModel):
    text: str

@app.post("/command")
async def handle_command(cmd: VoiceCommand):
    try:
        response = process_command(cmd.text)
        return {"reply": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/proactive")
async def proactive():
    suggestion = get_proactive_suggestion()
    if suggestion:
        return {"suggestion": suggestion}
    return {"suggestion": None}

@app.get("/")
def root():
    return {"message": "AI Assistant Backend Running"}
