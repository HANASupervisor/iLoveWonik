import numpy as np
import faiss
import requests

from sentence_transformers import SentenceTransformer


# ==================================================
# 0. 환경 설정
# ==================================================

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"

EMBEDDING_MODEL = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)

CHUNK_SIZE = 150
CHUNK_OVERLAP = 30
TOP_K = 3


# ==================================================
# 1. 회사 규정 문서 준비
# ==================================================

def load_document():

    document = """
제1조 연차휴가 신청
직원은 연차휴가를 사용하려면 사내 인사시스템에서
휴가 날짜를 선택하고 신청서를 제출해야 한다.
휴가 신청 내역은 승인 절차를 거쳐 확정된다.

제2조 휴가 사용 시 주의사항
직원은 휴가를 사용하기 전에 업무 일정을 확인해야 한다.
필요한 경우 업무 인수인계를 진행해야 한다.
3일 이상의 연속 휴가는 팀장의 승인을 받아야 한다.

제3조 연차휴가 일수
직원의 연차휴가 일수는 근속연수 및 회사 규정에 따라
결정된다. 본 예제에서는 기본 연차휴가를 15일로
설정한다. 추가 휴가 일수는 별도 규정에 따른다.

제4조 복리후생
회사는 직원에게 식대 지원, 건강검진 지원,
교육비 지원 등의 복리후생 제도를 제공한다.
세부 지원 기준은 회사 복리후생 규정에 따른다.

제5조 국내 출장비
국내 출장비는 1일 5만원이다.
숙박비는 1박당 최대 10만원까지 실비로 지원한다.
교통비는 KTX 일반실 기준으로 지원한다.
"""

    return document.strip()


# 2. Chunking 함수
def split_document(document, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    if chunk_size <= 0:
        raise ValueError("chunk_size는 0보다 커야 합니다.")

    if not 0 <= overlap < chunk_size:
        raise ValueError("overlap은 chunk_size보다 작아야 합니다.")

    chunks = []
    start = 0

    while start < len(document):
        # start부터 chunk_size만큼 더해지면서 마지막까지 쪼개기
        end = min(start + chunk_size, len(document))
        # 문서 길이만큼 자르고 chunks에 넣기
        chunk = document[start: end]
        chunks.append(chunk)

        if end == len(document):
            break

        start += chunk_size - overlap

    return chunks


# 3. Embedding Model 준비
def load_embedding_model():
    print("\nEmbedding Model Loading...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    print("Embedding Model Ready")
    return model


# 4. Chunk Embedding 생성
def create_embeddings(model, chunks):
    vectors = model.encode(chunks, show_progress_bar=False)

    vectors = np.array(vectors, dtype="float32")

    return vectors

# 5. FAISS Index 생성
def build_faiss_index(vectors):

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(vectors)

    return index

# ==================================================
# 6. Query Embedding + Retrieval
# ==================================================

def retrieve_chunks(
    query,
    model,
    index,
    chunks,
    top_k=TOP_K
):

    if top_k < 1:
        raise ValueError(
            "top_k는 1 이상이어야 합니다."
        )

    # Query Embedding
    query_vector = model.encode([query])

    query_vector = np.asarray(
        query_vector,
        dtype="float32"
    )

    # Top-K Retrieval
    k = min(
        top_k,
        index.ntotal
    )

    distances, indices = index.search(
        query_vector,
        k
    )

    # 검색 결과 정리
    results = []

    for rank, idx in enumerate(indices[0]):

        if idx < 0:
            continue

        results.append({
            "rank": rank + 1,
            "chunk_id": int(idx),
            "distance": float(
                distances[0][rank]
            ),
            "text": chunks[idx]
        })

    return results


# ==================================================
# 7. Context Builder
# ==================================================

def build_context(results):

    context_parts = []

    for result in results:

        context_parts.append(
            f"[Chunk {result['chunk_id']}]\n"
            f"{result['text']}"
        )

    context = "\n\n".join(
        context_parts
    )

    return context


# ==================================================
# 8. Ollama 답변 생성
# ==================================================

def generate_answer(query, context):

    prompt = f"""
당신은 회사 규정 문서를 기반으로 답변하는
AI Assistant입니다.

다음 규칙을 따르세요.

1. 제공된 Context를 근거로 답변하세요.
2. Context에 없는 정보는 추측하지 마세요.
3. 답변을 확인할 수 없다면
   "제공된 문서에서 확인할 수 없습니다."
   라고 답변하세요.
4. 답변은 한국어로 간결하게 작성하세요.

[Context]
{context}

[Question]
{query}

[Answer]
"""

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

    return response.json()["response"]


# ==================================================
# 9. Offline Indexing
# ==================================================

def prepare_rag():

    document = load_document()

    print("\n[1] Document Loading")
    print("Document Length:", len(document))

    chunks = split_document(
        document,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP
    )

    print("\n[2] Chunking")
    print("Chunk Count:", len(chunks))

    model = load_embedding_model()

    vectors = create_embeddings(
        model,
        chunks
    )

    print("\n[3] Embedding")
    print("Vector Shape:", vectors.shape)

    index = build_faiss_index(
        vectors
    )

    print("\n[4] FAISS Index")
    print("Index Vector Count:", index.ntotal)

    return model, index, chunks


# ==================================================
# 10. Online RAG Pipeline
# ==================================================

def rag_pipeline(
    query,
    model,
    index,
    chunks,
    top_k=TOP_K
):

    # Step 1. Retrieval
    results = retrieve_chunks(
        query,
        model,
        index,
        chunks,
        top_k=top_k
    )

    # Step 2. Context
    context = build_context(
        results
    )

    # Step 3. Generation
    answer = generate_answer(
        query,
        context
    )

    return answer, results


# ==================================================
# 11. 검색 결과 출력 함수
# ==================================================

def print_retrieval_results(results):

    print("\n[Retrieved Chunks]")

    for result in results:

        print("\n" + "-" * 50)

        print(
            "Rank:",
            result["rank"]
        )

        print(
            "Chunk ID:",
            result["chunk_id"]
        )

        print(
            "L2 Distance:",
            round(result["distance"], 4)
        )

        print("Content:")
        print(result["text"])


# ==================================================
# 12. 질문별 실험 함수
# ==================================================

def run_query_experiment(
    questions,
    model,
    index,
    chunks
):

    comparison = []

    for query in questions:

        print("\n" + "=" * 70)
        print("QUESTION:", query)
        print("=" * 70)

        answer, results = rag_pipeline(
            query,
            model,
            index,
            chunks,
            top_k=TOP_K
        )

        print_retrieval_results(
            results
        )

        print("\n[Final Answer]")
        print(answer)

        comparison.append({
            "query": query,
            "chunk_ids": [
                r["chunk_id"]
                for r in results
            ],
            "answer": answer
        })

    return comparison


# ==================================================
# 13. 결과 요약 함수
# ==================================================

def print_comparison(comparison):

    print("\n" + "=" * 70)
    print("QUESTION COMPARISON SUMMARY")
    print("=" * 70)

    for i, item in enumerate(
        comparison,
        start=1
    ):

        print(f"\nQuestion {i}")
        print("Query:", item["query"])

        print(
            "Retrieved Chunk IDs:",
            item["chunk_ids"]
        )

        print("Answer:", item["answer"])


# ==================================================
# 14. Main
# ==================================================

def main():

    print("=" * 70)
    print("RAG Mini 실습 ① — 질문을 바꿔보자")
    print("=" * 70)

    # --------------------------------------
    # Offline Indexing
    # 최초 1회 실행
    # --------------------------------------

    model, index, chunks = prepare_rag()

    # --------------------------------------
    # 실습 A: 서로 다른 질문 비교
    # --------------------------------------

    questions = [
        "연차휴가는 어떻게 신청하나요?",
        "휴가 사용 시 주의사항은 무엇인가요?",
        "근속연수에 따른 휴가 일수는 얼마인가요?",
        "복리후생 제도에는 어떤 것들이 있나요?"
    ]

    print("\n[실습 A] 서로 다른 질문 비교")

    comparison_a = run_query_experiment(
        questions,
        model,
        index,
        chunks
    )

    print_comparison(
        comparison_a
    )

    # --------------------------------------
    # 실습 B: 비슷한 의미의 질문 비교
    # --------------------------------------

    similar_questions = [
        "연차휴가는 어떻게 신청하나요?",
        "휴가 신청 방법을 알려주세요.",
        "회사에서 연차를 쓰려면 어떻게 해야 하나요?"
    ]

    print("\n[실습 B] 유사한 질문 표현 비교")

    comparison_b = run_query_experiment(
        similar_questions,
        model,
        index,
        chunks
    )

    print_comparison(
        comparison_b
    )

    print("\n실습이 완료되었습니다.")


if __name__ == "__main__":
    main()

