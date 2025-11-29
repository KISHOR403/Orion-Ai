from pydantic import BaseModel
from typing import Optional, Dict, Any

class Event(BaseModel):
    event_id: str
    event_type: str
    source: str
    timestamp: str
    payload: Dict[str, Any]
    priority: Optional[str] = "normal"
