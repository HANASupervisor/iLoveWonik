from pydantic import BaseModel, Field


class EchoRequest(BaseModel):
    """Echo API 요청 모델: 1~200자 문자열 message를 필수로 받습니다."""

    message: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="반환할 메시지",
        examples=["안녕하세요!"],
    )
