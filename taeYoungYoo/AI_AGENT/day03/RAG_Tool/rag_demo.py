from src.rag_search import index_documents, document_search

if __name__ == "__main__":
    print("Indexed:", index_documents())
    for item in document_search("연차휴가 신청 방법"):
        print(item)
