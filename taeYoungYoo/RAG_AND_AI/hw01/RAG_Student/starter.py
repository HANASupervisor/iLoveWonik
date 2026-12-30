"""강사용 실행 예시. 작업 폴더는 이 파일의 위치를 기준으로 한다."""
import argparse,csv,json,time,hashlib
from pathlib import Path
import requests


ROOT=Path(__file__).resolve().parent

pdf_path = ROOT / "company_manual.pdf"

csv_path = ROOT / 'test_questions.csv'

baseline_config_json_path = ROOT / "baseline_config.json"
improved_config_json_path = ROOT / "improved_config.json"




def load_chunks(pdf_path, size, overlap):
    # TODO: PDF를 페이지별로 읽고 
    # 문자 단위 chunk와 id/text/metadata를 반환하세요. 
    # metadata에 source, page(1부터), start를 포함하세요.
    # raise NotImplementedError("load_chunks 구현 필요")
    from pypdf import PdfReader
    reader = PdfReader(str(pdf_path))
    # chunks길이 쪼개기
    chunks = []
    step = size - overlap

    # 페이지별로 텍스트 추출
    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        # 문자열 단위 chunking
        for start in range(0, len(text), step):
            chunk_text = text[start: start + size]

            # 각 chunk의 정보 저장
            chunk = {
                "id": f"page_{page_num}_start_{start}",
                'text': chunk_text,
                "metadata": {
                    'source': pdf_path.name,
                    'page': page_num,
                    'start': start
                }
            }

            chunks.append(chunk)

            # 마지막 chunk면 종료
            if start + size >= len(text):
                break

    return chunks


def build_index(chunks,model,directory):
    # TODO: 코사인 거리 Chroma 컬렉션을 생성하고 정규화한 SBERT 임베딩과 문서/메타데이터를 저장하세요. 재실행 시 이 컬렉션만 초기화하세요.
    import chromadb

    if not chunks:
        raise ValueError('인덱싱할 Chunk가 없습니다.')

    # 1. 인덱스 저장 폴더 생성
    directory.mkdir(parents=True, exist_ok=True)

    # 2. ChromaDB 클라인언트 생성
    client = chromadb.PersistentClient(
        path=str(directory)
    )

    collection_name = 'rag_chunks'

    # chromadb 초기화
    if collection_name in [
        collection.name for collection in client.list_collections()
    ]:
        client.delete_collection(name=collection_name)

    # 코사인 거리기반 컬렉션 생성
    collection = client.create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )

    # chunk 텍스트 추출
    texts = [chunk['text'] for chunk in chunks]

    # SBERT Embedding(L2 정규화)
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    # ChromaDB 저장(배치 단위)
    batch_size = 100

    for i in range(0, len(chunks), batch_size):
        batch = chunks[i: i + batch_size]

        collection.add(
            ids=[chunk['id'] for chunk in batch],
            documents = [chunk['text'] for chunk in batch],
            metadatas=[chunk['metadata'] for chunk in batch],
            embeddings=embeddings[i: i + batch_size].tolist()
        )

    return collection




def retrieve(question,model,collection,k):
    # TODO: 질문을 동일 모델로 임베딩하고 Top-K를 검색하세요. id/text/metadata/distance 사전 목록을 반환하세요.
    # 1. 저장된 chunk 수 확인
    count = collection.count()

    if count == 0:
        return []

    # 2. 질문 Embedding (문서와 동일하게 정규화)
    query_embedding = model.encode(
        [question],
        normalize_embeddings=True,
        show_progress_bar=False
    )

    # 3. ChromaDB에서 Top-K 검색
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=min(k, count),
        include = [
            'documents',
            'metadatas',
            'distances'
        ]
    )

    # 4. 결과를 사전 목록으로 변환
    hits = []

    for chunk_id, text, metadata, distance in zip(
        results["ids"][0],
        results['documents'][0],
        results['metadatas'][0],
        results['distances'][0]
    ):
        hits.append({
            'id': chunk_id,
            'text': text,
            'metadata': metadata,
            'distance': float(distance)
        })

    return hits
    


def make_prompt(question,hits,kind):
    # TODO: 검색 결과를 [번호], 파일명, 페이지와 함께 Context로 구성하세요. basic/grounded 두 종류를 지원하세요.
    # 1. 검색된 Chunk를 Context로 변환
    contexts = []

    for i, hit in enumerate(hits, start=1):
        metadata = hit['metadata']

        context = (
            f"[{i}] "
            f"파일명: {metadata['source']} | "
            f"페이지: {metadata['page']}\n"
            f"{hit['text']}"
        )
        contexts.append(context)

    # 2. Context들을 하나의 문자열로 결합
    context_text = (
        "\n\n".join(contexts)
        if contexts
        else "검색된 문서가 없습니다."
    )

    # 3. Prompt 종류에 따른 지시문 설정
    if kind == "basic":
        instruction = (
            "다음 참고 문서를 읽고 "
            "사용자의 질문에 한국어로 답변하세요."
        )

    elif kind == "grounded":
        instruction = (
            "당신은 사내 규정 문서 기반 Q&A 시스템입니다.\n"
            "다음 규칙을 반드시 지키세요.\n"
            "1. 제공된 Context에 있는 정보만 사용하세요.\n"
            "2. Context에 없는 사실이나 수치를 추측하지 마세요.\n"
            "3. 근거가 불충분하면 "
            "'제공된 문서에서 확인할 수 없습니다.'라고 답하세요.\n"
            "4. 답변에는 참고한 문서 번호와 페이지를 표시하세요.\n"
            "5. 질문에 필요한 내용만 간결하게 답변하세요."
        )

    else:
        raise ValueError(
            f"지원하지 않는 Prompt 종류입니다: {kind}"
        )

    # 4. 최종 Prompt 생성
    prompt = (
        f"{instruction}\n\n"
        f"[Context]\n{context_text}\n\n"
        f"[Question]\n{question}\n\n"
        f"[Answer]\n"
    )

    return prompt


def answer(prompt,cfg):
    response=requests.post(cfg['ollama_url'].rstrip('/')+'/api/generate',json={'model':cfg['llm'],'prompt':prompt,'stream':False,'options':{'temperature':cfg['temperature'],'seed':cfg['seed'],'num_predict':512}},timeout=180)
    response.raise_for_status()
    return response.json()['response']

def main():
    from sentence_transformers import SentenceTransformer
    p=argparse.ArgumentParser()
    p.add_argument('--config',default='baseline_config.json')
    p.add_argument('--run-id',default='baseline')
    p.add_argument('--question')
    a=p.parse_args()
    if not a.run_id.replace('_','').replace('-','').isalnum(): 
        raise ValueError('run-id는 영문, 숫자, 밑줄, 하이픈만 사용하세요.')
    cfg=json.loads((ROOT/a.config).read_text(encoding='utf-8'))
    
    model=SentenceTransformer(cfg['embedding_model'])
    chunks=load_chunks(ROOT/'company_manual.pdf',cfg['chunk_size'],cfg['overlap'])
    directory=ROOT/'indexes'/a.run_id
    collection=build_index(chunks,model,directory)
    print('chunks:',len(chunks),'첫 metadata:',chunks[0]['metadata'])
    questions=[{'question_id':'custom','question':a.question}] if a.question else list(csv.DictReader((ROOT/'test_questions.csv').open(encoding='utf-8-sig')))
    out=ROOT/'results'/a.run_id;out.mkdir(parents=True,exist_ok=True)
    (out/'config.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding='utf-8')
    rows=[];debug=[]

    for q in questions:
        start=time.perf_counter()
        hits=retrieve(q['question'],model,collection,cfg['top_k'])
        prompt=make_prompt(q['question'],hits,cfg['prompt'])
        result=answer(prompt,cfg)
        pages=';'.join(str(h['metadata']['page']) for h in hits)
        rows.append(dict(run_id=a.run_id,question_id=q['question_id'],question=q['question'],retrieved_pages=pages,answer=result,elapsed_sec=round(time.perf_counter()-start,2),evidence_hit='',answer_score='',abstention_ok='',notes=''))
        debug.append({'question_id':q['question_id'],
                      'hits':hits,
                      'prompt':prompt,
                      'answer':result})
        print(q['question_id'],
              result,
              '\n참고 페이지:',pages)
    with (out/'evaluation_results.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (out/'debug.json').write_text(json.dumps(debug,ensure_ascii=False,indent=2),encoding='utf-8')
    print('saved:',out)
if __name__=='__main__': main()
