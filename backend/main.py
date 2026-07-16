from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, get_db
from pydantic import BaseModel
from agent.graph import run_agent


models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI First HCP CRM API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "HCP CRM API is running"
    }


@app.post(
    "/interactions",
    response_model=schemas.InteractionResponse
)
def create_interaction(
    interaction: schemas.InteractionCreate,
    db: Session = Depends(get_db)
):
    new_interaction = models.Interaction(
        hcp_name=interaction.hcp_name,
        interaction_type=interaction.interaction_type,
        topics_discussed=interaction.topics_discussed,
        sentiment=interaction.sentiment,
        outcomes=interaction.outcomes,
        follow_up=interaction.follow_up
    )

    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction)

    return new_interaction
class AIChatRequest(BaseModel):
    message: str


@app.post("/ai/chat")
def ai_chat(request: AIChatRequest):
    response = run_agent(request.message)

    return {
        "response": response
    }