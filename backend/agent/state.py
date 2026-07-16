from typing import TypedDict, Optional


class AgentState(TypedDict, total=False):
    message: str
    interaction_id: Optional[int]
    action: str
    result: str