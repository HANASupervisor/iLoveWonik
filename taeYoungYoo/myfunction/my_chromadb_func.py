
import numpy as np
import chromadb

from sentence_transformers import SentenceTransformer
from chromadb.api.models.Collection import Collection


# ============================================================
# 1. Embedding Model
# ============================================================

def load_embedding_model(model_name: str) -> SentenceTransformer:
    """임베딩 모델을 로드한다."""
    return SentenceTransformer(model_name)


def embed_texts(model: SentenceTransformer, texts: list[str]) -> np.ndarray:
    """텍스트를 임베딩 벡터로 변환한다."""
    return np.asarray(model.encode(texts), dtype=np.float32)


# ============================================================
# 2. Document Processing
# ============================================================

def split_document(document: str) -> list[str]:
    """빈 줄을 기준으로 문서를 Chunking한다."""
    return [
        chunk.strip()
        for chunk in document.strip().split("\n\n")
        if chunk.strip()
    ]


def create_metadata(chunks: list[str], source: str) -> list[dict]:
    """각 Chunk의 메타데이터를 생성한다."""
    return [
        {"source": source, "article": i + 1}
        for i in range(len(chunks))
    ]


def create_ids(chunks: list[str], prefix: str) -> list[str]:
    """각 Chunk의 고유 ID를 생성한다."""
    return [
        f"{prefix}_{i + 1}"
        for i in range(len(chunks))
    ]


# ============================================================
# 3. ChromaDB Connection
# ============================================================

def get_chroma_client(db_path: str):
    """영구 저장형 ChromaDB 클라이언트를 생성한다."""
    return chromadb.PersistentClient(path=db_path)


def get_collection(client, collection_name: str) -> Collection:
    """Collection을 조회하거나 없으면 생성한다."""
    return client.get_or_create_collection(
        name=collection_name,
        configuration={"hnsw": {"space": "cosine"}},
    )


# ============================================================
# 4. Vector Storage
# ============================================================

def upsert_documents(
    collection: Collection,
    ids: list[str],
    embeddings: np.ndarray,
    documents: list[str],
    metadatas: list[dict]
) -> None:
    """벡터, 문서, 메타데이터를 ChromaDB에 저장한다."""

    if not (len(ids) == len(embeddings) == len(documents) == len(metadatas)):
        raise ValueError("저장 데이터의 개수가 일치하지 않습니다.")

    if not documents:
        raise ValueError("저장할 문서가 없습니다.")

    collection.upsert(
        ids=ids,
        embeddings=embeddings.tolist(),
        documents=documents,
        metadatas=metadatas,
    )


def validate_storage(
    collection: Collection,
    ids: list[str],
    documents: list[str]
) -> bool:
    """지정한 ID의 문서가 정상 저장되었는지 검증한다."""

    stored = collection.get(
        ids=ids,
        include=["documents"]
    )

    stored_map = dict(
        zip(stored["ids"], stored["documents"])
    )

    return all(
        stored_map.get(doc_id) == document
        for doc_id, document in zip(ids, documents)
    )


# ============================================================
# 5. Vector Similarity Search
# ============================================================

def search_similar_documents(
    collection: Collection,
    query_embedding: np.ndarray,
    top_k: int = 3
) -> list[dict]:
    """쿼리 임베딩과 유사한 문서를 검색한다."""

    if top_k < 1:
        raise ValueError("top_k는 1 이상이어야 합니다.")

    if collection.count() == 0:
        return []

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    search_results = []

    for doc_id, distance, document, metadata in zip(
        results["ids"][0],
        results["distances"][0],
        results["documents"][0],
        results["metadatas"][0],
    ):
        search_results.append({
            "id": doc_id,
            "distance": float(distance),
            "document": document,
            "metadata": metadata,
        })

    return search_results


# ============================================================
# 6. Presentation
# ============================================================

def display_search_results(results: list[dict]) -> None:
    """검색 결과를 콘솔에 출력한다."""

    if not results:
        print("검색 결과가 없습니다.")
        return

    print("\n===== Top-K Search Results =====")

    for rank, result in enumerate(results, start=1):
        print(f"\nRank {rank}")
        print("ID:", result["id"])
        print("Distance:", result["distance"])
        print("Context:", result["document"])
        print("Metadata:", result["metadata"])


# ============================================================
# 7. Main - Pipeline Orchestration
# ============================================================

def main():

    document = """
제1조 출장 신청
직원은 출장을 진행하기 전에 부서장의 사전 승인을 받아야 한다.

제2조 출장비
출장 중 발생한 교통비와 식비는 회사 규정에 따라 실비로 정산한다.

제3조 숙박비
출장 시 숙박비는 1박당 최대 10만 원까지 지원한다.

제4조 정산 절차
출장을 마친 직원은 7일 이내에 영수증과 출장 보고서를 제출해야 한다.

제5조 해외 출장
해외 출장 시 항공권과 숙박비는 별도의 해외 출장 규정에 따른다.
"""

    # Step 1. 모델 로드
    model = load_embedding_model(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 2. Chunking
    chunks = split_document(document)

    # Step 3. Metadata & IDs
    metadatas = create_metadata(chunks, "travel_policy.txt")
    ids = create_ids(chunks, "travel_policy_article")

    # Step 4. Embedding 생성
    embeddings = embed_texts(model, chunks)

    # Step 5. ChromaDB 연결
    client = get_chroma_client("./chroma_travel_db")
    collection = get_collection(client, "travel_policy")

    # Step 6. 데이터 저장
    upsert_documents(
        collection=collection,
        ids=ids,
        embeddings=embeddings,
        documents=chunks,
        metadatas=metadatas,
    )

    # Step 7. 저장 검증
    assert validate_storage(collection, ids, chunks)
    print("Vector Store 검증 완료")

    # Step 8. 사용자 질문
    query = "출장할 때 숙박비는 얼마까지 지원되나요?"

    # Step 9. Query Embedding
    query_embedding = embed_texts(model, [query])

    # Step 10. Similarity Search
    results = search_similar_documents(
        collection=collection,
        query_embedding=query_embedding,
        top_k=3,
    )

    # Step 11. 결과 출력
    print("\nQuery:", query)
    display_search_results(results)

    # Step 12. Pipeline Summary
    print("\n===== Pipeline Summary =====")
    print("Chunk Count:", len(chunks))
    print("Embedding Shape:", embeddings.shape)
    print("Stored Vector Count:", collection.count())
    print("Query Shape:", query_embedding.shape)
    print("Retrieved Chunk Count:", len(results))

    print("\nMini 실습 완료! (Modular ChromaDB)")


if __name__ == "__main__":
    main()
