from pydantic import BaseModel
from typing import List, Optional


class Observation(BaseModel):
    ticket_text: str
    urgency: int
    history: List[str]


class Action(BaseModel):
    action_type: str  # reply / escalate / close


class Reward(BaseModel):
    score: float
    reason: str