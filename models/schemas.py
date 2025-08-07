from pydantic import BaseModel, Field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Any


class Sender(str, Enum):
    user = "user"
    system = "system"

class Message(BaseModel):
    message_id: str = Field(..., description="Unique identifier for the message")
    session_id: str = Field(..., description="Identifier for the session")
    content: str = Field(..., description="Content of the message")
    timestamp: datetime = Field(..., description="Timestamp of when the message was created (ISO 8601)")
    sender: Sender = Field(..., description="Sender of the message ('user' or 'system')")

class Metadata(BaseModel):
    word_count: int = Field(..., description="Number of words in this message")
    character_count: int = Field(..., description="Number of characters in this message")
    processed_at: str = Field(..., description="Timestamp when server processed the message (ISO 8601, UTC)")

class MessageResponse(BaseModel):
    status: str
    data: Dict[str, Any]

