from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class HCPBase(BaseModel):
    name: str
    specialty: Optional[str] = None
    organization: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

class HCPCreate(HCPBase):
    pass

class HCP(HCPBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class InteractionBase(BaseModel):
    hcp_id: int
    interaction_type: str
    date: datetime
    duration_minutes: Optional[int] = None
    summary: Optional[str] = None
    topics_discussed: Optional[List[str]] = None
    follow_up_actions: Optional[List[str]] = None
    sentiment: Optional[str] = None
    products_mentioned: Optional[List[str]] = None

class InteractionCreate(InteractionBase):
    pass

class InteractionUpdate(BaseModel):
    interaction_type: Optional[str] = None
    date: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    summary: Optional[str] = None
    topics_discussed: Optional[List[str]] = None
    follow_up_actions: Optional[List[str]] = None
    sentiment: Optional[str] = None
    products_mentioned: Optional[List[str]] = None

class Interaction(InteractionBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    message: str
    hcp_id: Optional[int] = None

class ChatResponse(BaseModel):
    response: str
    interaction_data: Optional[dict] = None
