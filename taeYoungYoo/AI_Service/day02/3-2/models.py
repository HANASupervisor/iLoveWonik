from typing import Self
from pydantic import BaseModel, Field, model_validator

class EchoRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=200, description="반환할 메시지", examples=["안녕하세요!"])
    min_length: int = Field(default=1, ge=1, le=200, description="메시지의 최소 허용 길이")
    max_length: int = Field(default=200, ge=1, le=200, description="메시지의 최대 허용 길이")

    @model_validator(mode="after")
    def validate_message_length(self) -> Self:
        if self.min_length > self.max_length:
            raise ValueError("min_length는 max_length보다 클 수 없습니다.")
        length = len(self.message)
        if length < self.min_length:
            raise ValueError(f"메시지는 최소 {self.min_length}글자여야 합니다.")
        if length > self.max_length:
            raise ValueError(f"메시지는 최대 {self.max_length}글자여야 합니다.")
        return self
