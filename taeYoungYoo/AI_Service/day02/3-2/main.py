from fastapi import FastAPI
from models import EchoRequest

app = FastAPI(title="JSON Input Change API", description="JSON 입력값 변경 실습", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/echo")
def echo(request: EchoRequest):
    return {"message": request.message, "echo": request.message, "min_length": request.min_length, "max_length": request.max_length}
