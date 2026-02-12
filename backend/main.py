from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models, schemas
from pydantic import BaseModel
from agent import run_agent
import json
from tools import log_interaction_tool
import re


app = FastAPI(title="AI CRM HCP Backend")
origins = [
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)


class ChatInput(BaseModel):
    message: str

@app.get("/")
def root():
    return {"message": "AI CRM Backend Running Successfully"}

# ---------------- LOG INTERACTION ----------------
@app.post("/log")
def log_interaction(data: schemas.InteractionCreate, db: Session = Depends(get_db)):
    interaction = models.Interaction(**data.dict())
    db.add(interaction)
    db.commit()
    db.refresh(interaction)
    return interaction

# ---------------- EDIT INTERACTION ----------------
@app.put("/edit/{interaction_id}")
def edit_interaction(interaction_id: int, data: schemas.InteractionUpdate, db: Session = Depends(get_db)):
    interaction = db.query(models.Interaction).filter(models.Interaction.id == interaction_id).first()

    if not interaction:
        return {"error": "Interaction not found"}

    if data.doctor_name:
        interaction.doctor_name = data.doctor_name
    if data.sentiment:
        interaction.sentiment = data.sentiment
    if data.follow_up_date:
        interaction.follow_up_date = data.follow_up_date

    db.commit()
    return {"message": "Interaction updated"}

# ---------------- HISTORY ----------------
@app.get("/history/{doctor_name}")
def get_history(doctor_name: str, db: Session = Depends(get_db)):
    interactions = db.query(models.Interaction)\
        .filter(models.Interaction.doctor_name == doctor_name)\
        .all()

    return interactions


@app.post("/chat")
async def chat_with_agent(data: ChatInput):

    # Step 1: AI extraction
    extracted = run_agent(data.message)

    try:
        info = json.loads(extracted)
    except:
        return {"response": "AI could not understand message"}

    # Step 2: save to database
    log_interaction_tool.invoke(json.dumps(info))


    # Step 3: SEND EXTRACTED DATA TO FRONTEND
    return {
        "response": "Interaction successfully logged",
        "extracted": info
    }
