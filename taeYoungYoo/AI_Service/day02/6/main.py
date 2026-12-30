import logging
from fastapi import FastAPI, HTTPException
from models import AgentRequest, AgentResponse
from agent import run_agent

logger = logging.getLogger(__name__)
app = FastAPI(title="MCP Agent API", version="1.0.0")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/agent", response_model=AgentResponse)
async def agent_endpoint(request: AgentRequest):
    try:
        result = await run_agent(
            message=request.message,
            tools=request.tools,
            context=request.context,
            options=request.options,
        )
        return AgentResponse(**result)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Agent execution failed")
        raise HTTPException(status_code=500, detail="Agent 실행 중 내부 오류가 발생했습니다.") from exc
