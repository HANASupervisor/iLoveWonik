from fastapi import FastAPI, HTTPException
from models import ChatRequest, ChatResponse
from ollama_client import ask_ollama, OllamaError

app = FastAPI(
    title='Ollama LLM Chat API',
    description='Swagger UI에서 Ollama LLM에 질문을 전송하는 실습 API',
    version='1.0.0', docs_url='/docs', redoc_url='/redoc'
)

@app.get('/', tags=['System'])
def root():
    return {'message': 'Ollama Chat API Server', 'status': 'running'}

@app.get('/health', tags=['System'])
def health_check():
    return {'status': 'ok', 'service': 'ollama-chat-api'}

@app.post('/chat', response_model=ChatResponse, tags=['Chat'], summary='LLM 질문 전송',
          responses={400: {'description': '스트리밍 미지원'},
                     422: {'description': '요청 데이터 검증 오류'},
                     502: {'description': 'Ollama 호출 오류'}})
def chat(request: ChatRequest):
    if request.stream:
        raise HTTPException(status_code=400, detail='이번 실습에서는 stream=false만 지원합니다.')
    try:
        answer = ask_ollama(message=request.message, model=request.model)
    except OllamaError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return ChatResponse(message=answer, model=request.model, stream=False)
