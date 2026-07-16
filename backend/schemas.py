from pydantic import BaseModel
from typing import Optional


class InteractionCreate(BaseModel):
    hcp_name: str
    interaction_type: str
    topics_discussed: Optional[str] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up: Optional[str] = None


class InteractionUpdate(BaseModel):
    hcp_name: Optional[str] = None
    interaction_type: Optional[str] = None
    topics_discussed: Optional[str] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up: Optional[str] = None


class InteractionResponse(InteractionCreate):
    id: int

    model_config = {
        "from_attributes": True
    }