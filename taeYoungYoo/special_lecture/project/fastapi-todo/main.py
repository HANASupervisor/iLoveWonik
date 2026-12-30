from fastapi import FastAPI

# 1. Fastapi인스턴스 생성
app = FastAPI(
    title="Todo API",
    description="FastAPI 입문용 Todo 관리 프로젝트",
    version="1.0.0"
)

# 2. 기본 API
@app.get("/")
def read_root():
    return {
        "message": "Hello FastAPI"
    }

# 3. 서버 상태 확인 API
@app.get("/health")
def health_check():
    return {
        'status': 'ok'
    }


# 4. Path Parameter
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "message": f"{user_id}번 사용자입니다."
    }


# 5. Query Parameter
@app.get('/search')
def search_items(keyword:str, limit: int = 10):
    return {
        "keyword": keyword,
        'limit': limit
    }


