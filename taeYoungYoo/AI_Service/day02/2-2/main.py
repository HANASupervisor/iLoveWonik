from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="First FastAPI Application", description="Mini Practice 02 - Health Check API", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI!"}

@app.get("/health")
def health_check():
    current_time = datetime.now(timezone.utc)
    return {"status": "ok", "message": "FastAPI is running", "time": current_time.isoformat()}
