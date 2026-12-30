from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="First FastAPI Application", description="Part 2 - FastAPI GET Endpoint Practice", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI!"}

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "FastAPI is running", "time": datetime.now(timezone.utc).isoformat()}

@app.get("/greet")
def greet(name: str = "AI"):
    return {"message": f"Hello, {name}!", "name": name}
