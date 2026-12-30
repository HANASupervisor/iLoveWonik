import time

import numpy as np
import faiss
import requests

from sentence_transformers import SentenceTransformer


# ============================================
# 1. 환경 설정
# ============================================

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"

EMBEDDING_MODEL = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)

NO_ANSWER = "제공된 문서에서 확인할 수 없습니다."


# ============================================
# 2. 검색 대상 Chunk
# ============================================

chunks = [
    "RAG는 Retrieval-Augmented Generation의 약자로, "
    "외부 문서를 검색하여 LLM 답변 생성을 보강하는 기술입니다.",

    "Embedding은 텍스트의 의미를 숫자 벡터로 "
    "변환하는 과정입니다.",

    "Vector DB는 Embedding 벡터를 저장하고 "
    "유사한 데이터를 검색하는 시스템입니다.",

    "Retrieval은 사용자 질문과 관련된 문서를 "
    "검색하는 과정입니다.",

    "Chunking은 긴 문서를 작은 단위로 "
    "나누는 과정입니다.",

    "RAG는 검색된 문서를 Context로 구성하여 "
    "LLM이 답변 생성에 참고하도록 합니다."
]


# ============================================
# 3. Embedding 모델 및 FAISS 준비
# ============================================

print("Embedding 모델 로딩 중...")

model = SentenceTransformer(EMBEDDING_MODEL)

chunk_embeddings = model.encode(
    chunks,
    convert_to_numpy=True,
    normalize_embeddings=True
)

chunk_embeddings = np.asarray(
    chunk_embeddings,
    dtype="float32"
)

dimension = chunk_embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)
index.add(chunk_embeddings)

print("FAISS 준비 완료")
print("Vector Count:", index.ntotal)


# ============================================
# 4. Retrieval + Score
# ============================================

def retrieve_with_scores(question, k=3):

    query_vector = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_vector = np.asarray(
        query_vector,
        dtype="float32"
    )

    search_k = min(k, len(chunks))

    scores, indices = index.search(
        query_vector,
        search_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx >= 0:
            results.append({
                "chunk": chunks[idx],
                "score": float(score),
                "index": int(idx)
            })

    return results


# ============================================
# 5. Context Builder
# ============================================

def build_context(retrieved_results):

    if not retrieved_results:
        return ""

    return "\n\n".join(
        f"[문서 {i}]\n{item['chunk']}"
        for i, item in enumerate(retrieved_results, 1)
    )


# ============================================
# 6. Prompt Builder
# ============================================

def build_prompt(context, question):

    return f"""
당신은 문서 기반 질의응답 AI입니다.

[답변 규칙]
1. 반드시 제공된 Context를 근거로 답변하세요.
2. 문서에 없는 정보는 추측하지 마세요.
3. 답을 확인할 수 없다면 다음과 같이 답하세요.
   "{NO_ANSWER}"
4. 근거 없는 숫자나 날짜를 생성하지 마세요.
5. 답변은 간결하고 명확하게 작성하세요.

[Context]
{context}

[Question]
{question}
"""


# ============================================
# 7. Ollama API 호출
# ============================================

def call_ollama(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0
            }
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]


# ============================================
# 8. End-to-End RAG + Debug
# ============================================

def rag_query(question, k=3, debug=False):

    total_start = time.perf_counter()

    # ----------------------------------------
    # 1. Retrieval
    # ----------------------------------------

    retrieval_start = time.perf_counter()

    retrieved_results = retrieve_with_scores(
        question,
        k=k
    )

    retrieval_time = (
        time.perf_counter() - retrieval_start
    )

    # ----------------------------------------
    # 2. Context
    # ----------------------------------------

    context_start = time.perf_counter()

    context = build_context(retrieved_results)

    context_time = (
        time.perf_counter() - context_start
    )

    # ----------------------------------------
    # 3. Prompt
    # ----------------------------------------

    prompt_start = time.perf_counter()

    prompt = build_prompt(context, question)

    prompt_time = (
        time.perf_counter() - prompt_start
    )

    # ----------------------------------------
    # 4. Generation
    # ----------------------------------------

    generation_start = time.perf_counter()

    if retrieved_results:
        answer = call_ollama(prompt)
    else:
        answer = NO_ANSWER

    generation_time = (
        time.perf_counter() - generation_start
    )

    # ----------------------------------------
    # 5. Total Time
    # ----------------------------------------

    total_time = (
        time.perf_counter() - total_start
    )

    # ----------------------------------------
    # 6. Debug 정보 출력
    # ----------------------------------------

    if debug:

        print("\n" + "=" * 60)
        print("RAG DEBUG INFORMATION")
        print("=" * 60)

        print("\n[1. Question]")
        print(question)

        print("\n[2. Retrieval Results]")

        for i, item in enumerate(retrieved_results, 1):
            print(f"\nChunk {i}")
            print("Index:", item["index"])
            print("Score:", round(item["score"], 4))
            print("Text:", item["chunk"])

        print("\n[3. Context]")
        print("Context Length:", len(context))
        print(context)

        print("\n[4. Prompt]")
        print("Prompt Length:", len(prompt))
        print(prompt)

        print("\n[5. Answer]")
        print(answer)

        print("\n[6. Performance]")

        print(
            f"Retrieval Time: {retrieval_time:.3f} sec"
        )

        print(
            f"Context Time: {context_time:.3f} sec"
        )

        print(
            f"Prompt Time: {prompt_time:.3f} sec"
        )

        print(
            f"Generation Time: {generation_time:.3f} sec"
        )

        print(
            f"Total Time: {total_time:.3f} sec"
        )

    return {
        "question": question,
        "retrieved_results": retrieved_results,
        "context": context,
        "prompt": prompt,
        "answer": answer,
        "timing": {
            "retrieval": retrieval_time,
            "context": context_time,
            "prompt": prompt_time,
            "generation": generation_time,
            "total": total_time
        }
    }


# ============================================
# 9. 테스트 질문
# ============================================

questions = [
    "RAG는 무엇인가요?",
    "Embedding은 왜 필요한가요?",
    "우리 회사의 2027년 해외 매출 목표는 얼마인가요?"
]


# ============================================
# 10. 프로그램 실행
# ============================================

def main():

    for question in questions:

        result = rag_query(
            question,
            k=3,
            debug=True
        )

        print("\n=== Final Answer ===")
        print(result["answer"])


# ============================================
# 11. 실행
# ============================================

if __name__ == "__main__":

    try:
        main()

    except requests.exceptions.ConnectionError:
        print("오류: Ollama 서버에 연결할 수 없습니다.")

    except requests.exceptions.Timeout:
        print("오류: Ollama 응답 시간이 초과되었습니다.")

    except requests.exceptions.RequestException as error:
        print("Ollama API 요청 오류:", error)