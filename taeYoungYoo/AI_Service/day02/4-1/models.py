from pydantic import BaseModel, Field
from config import OLLAMA_MODEL

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description='사용자가 입력한 질문')
    model: str = Field(default=OLLAMA_MODEL, min_length=1, description='Ollama 모델 이름')
    stream: bool = Field(default=False, description='스트리밍 여부 (이 실습은 false만 지원)')

class ChatResponse(BaseModel):
    message: str
    model: str
    stream: bool = False
