from typing import Any
from pydantic import BaseModel, Field

class AgentRequest(BaseModel):
    message: str = Field(min_length=1, description="사용자 질문")
    tools: list[str] | None = None
    context: dict[str, Any] | None = None
    options: dict[str, Any] | None = None

class AgentResponse(BaseModel):
    status: str
    answer: str
    tools: list[dict[str, Any]] = Field(default_factory=list)
    context: dict[str, Any] | None = None
    metadata: dict[str, Any] | None = None
