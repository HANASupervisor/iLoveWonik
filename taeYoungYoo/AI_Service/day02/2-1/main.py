from fastapi import FastAPI

app = FastAPI(
    title="My First FastAPI",
    description="Mini Practice 01 - FastAPI Installation and Run",
    version="1.0.0",
)


@app.get("/")
def read_root():
    return {"message": "Hello FastAPI!"}
