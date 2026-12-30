# ============================================
# RAG Day 1 - Part 6
# Mini 실습 ⑤ — Part 5 + Part 6 연결
#
# Question
#   ↓
# Embedding
#   ↓
# ChromaDB Retrieval
#   ↓
# Context Builder
#   ↓
# Prompt Builder
#   ↓
# Ollama LLM
#   ↓
# Final Answer
# ============================================

import chromadb
import requests

from sentence_transformers import SentenceTransformer


# --------------------------------------------
# 1. 환경 설정
# --------------------------------------------

EMBEDDING_MODEL = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)

LLM_MODEL = "llama3.2"

OLLAMA_URL = "http://localhost:11434/api/generate"


# --------------------------------------------
# 2. 샘플 문서
# --------------------------------------------

documents = [
    "휴가 신청은 사내 인사 시스템에서 진행합니다.",
    "휴가 신청 후 팀장의 승인이 필요합니다.",
    "승인이 완료되면 인사팀에서 최종 처리합니다.",
    "국내 출장비는 1일 5만원입니다.",
    "출장 숙박비는 별도로 실비 처리합니다.",
    "보안교육은 연 1회 실시합니다.",
    "연차휴가는 연간 15일입니다."
]


# --------------------------------------------
# 3. Embedding Model
# --------------------------------------------

print("Embedding Model Loading...")

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)


# --------------------------------------------
# 4. ChromaDB 생성
# --------------------------------------------

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="company_rules",
    metadata={"hnsw:space": "cosine"}
)


# --------------------------------------------
# 5. 문서 Embedding 및 저장
# --------------------------------------------

document_embeddings = embedding_model.encode(
    documents,
    normalize_embeddings=True
)

collection.upsert(
    ids=[
        f"doc_{i}"
        for i in range(len(documents))
    ],
    documents=documents,
    embeddings=document_embeddings.tolist()
)

print("Stored Documents:", collection.count())


# --------------------------------------------
# 6. Retrieval
# --------------------------------------------

def search_docs(question, top_k=3):

    question_embedding = embedding_model.encode(
        [question],
        normalize_embeddings=True
    )

    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=top_k
    )

    return results["documents"][0]


# --------------------------------------------
# 7. Context Builder
# --------------------------------------------

def build_context(chunks):

    context_parts = []

    for i, chunk in enumerate(chunks, 1):

        context_parts.append(
            f"[문서 {i}]\n{chunk}"
        )

    return "\n\n".join(context_parts)


# --------------------------------------------
# 8. Prompt Builder
# --------------------------------------------

def build_prompt(question, context):

    return f"""
당신은 회사 내부 문서에 근거하여
답변하는 AI 어시스턴트입니다.

[답변 규칙]

1. 제공된 Context의 정보만 사용하세요.
2. Context에 없는 내용은 추측하지 마세요.
3. 답을 찾을 수 없다면 반드시 다음 문장으로 답하세요.
   "제공된 문서에서 확인할 수 없습니다."
4. 답변은 정확하고 간결하게 작성하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""


# --------------------------------------------
# 9. Ollama LLM 호출
# --------------------------------------------

def call_llm(prompt):

    payload = {
        "model": LLM_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["response"]


# --------------------------------------------
# 10. 전체 RAG Pipeline
# --------------------------------------------

def rag_query(question, top_k=3):

    # Retrieval
    retrieved_chunks = search_docs(
        question,
        top_k=top_k
    )

    # Context
    context = build_context(
        retrieved_chunks
    )

    # Prompt
    prompt = build_prompt(
        question,
        context
    )

    # LLM
    answer = call_llm(prompt)

    return {
        "question": question,
        "retrieved_chunks": retrieved_chunks,
        "context": context,
        "prompt": prompt,
        "answer": answer
    }


# --------------------------------------------
# 11. 메인 프로그램
# --------------------------------------------

if __name__ == "__main__":

    print("\n===== RAG Pipeline Start =====")

    question = "휴가 신청 절차는 어떻게 되나요?"

    result = rag_query(
        question,
        top_k=3
    )

    print("\n===== Question =====")
    print(result["question"])

    print("\n===== Retrieved Chunks =====")

    for i, chunk in enumerate(
        result["retrieved_chunks"], 1
    ):
        print(f"[Chunk {i}] {chunk}")

    print("\n===== Context =====")
    print(result["context"])

    print("\n===== Final RAG Prompt =====")
    print(result["prompt"])

    print("\n===== Final Answer =====")
    print(result["answer"])

    print("\n===== RAG Pipeline Complete =====")