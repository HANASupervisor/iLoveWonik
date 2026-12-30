from fastapi import FastAPI
from models import EchoRequest

app = FastAPI(
    title="Echo API",
    description="HTTP POST와 JSON 데이터 처리 실습",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "message": "Echo API 서버가 실행 중입니다."}


@app.post("/echo")
def echo(request: EchoRequest):
    """검증된 message를 JSON으로 그대로 반환합니다."""
    user_message = request.message
    return {"message": user_message, "echo": user_message}
