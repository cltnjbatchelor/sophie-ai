
from typing import Literal, Optional
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=2000
    )

    mode: Optional[
        Literal[
            "companion",
            "professional",
            "teacher",
            "motivational",
            "focus",
            "emergency",
            "faith"
        ]
    ] = None

    conversation_id: Optional[str] = None