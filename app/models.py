from pydantic import BaseModel
from typing import List, Optional

class ChatMessage(BaseModel):
    role: str # 'user' or 'model'
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage] = []
    user_context: Optional[dict] = None

class ChatResponse(BaseModel):
    response: str
    status: str = "success"
