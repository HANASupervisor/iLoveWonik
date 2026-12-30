"""장표 27: 질문별 결과 출력 + CSV 기록. 정답 평가는 사람이 원본 PDF와 대조."""
import csv
from pathlib import Path
from src.rag import rag_answer
from src.config import ROOT

TEST_CASES = [
    ('직접 질문', '국내 출장 숙박비는 얼마인가요?'),
    ('유사 표현', '출장 시 호텔 비용 지원 한도는 얼마인가요?'),
    ('절차 질문', '출장비는 어떻게 정산하나요?'),
    ('조건 질문', '출장 전에 승인이 필요한가요?'),
    ('근거 없는 질문', '자동차 구입비를 지원하나요?'),
    ('제품 질문', '스마트센서 S100의 무상 보증 기간은?'),
    ('제품 질문', '데이터허브 H200에 연결할 수 있는 센서는 몇 대인가요?'),
]

def run_tests():
    records = []
    for i, (category, question) in enumerate(TEST_CASES, start=1):
        print('\n' + '=' * 65)
        print(f'TEST {i}: {category}\nQuestion: {question}')
        try:
            result = rag_answer(question, top_k=3)
            print('\n[Answer]\n', result['answer'])
            print('\n[Retrieved Chunks]')
            for j, chunk in enumerate(result['retrieved_chunks'], start=1):
                print(f"{j}. {chunk['source']} p.{chunk['page']} "
                      f"distance={chunk['distance']:.4f} | {chunk['content'][:120]}")
            sources = '; '.join(f"{s['source']} p.{s['page']}" for s in result['sources'])
            records.append({'type': category, 'question': question,
                            'answer': result['answer'], 'sources': sources,
                            'chunk_count': len(result['retrieved_chunks']),
                            'retrieval_pass': '', 'answer_pass': '', 'source_pass': '', 'memo': ''})
        except Exception as exc:
            print('실행 오류:', exc)
            records.append({'type': category, 'question': question, 'answer': '',
                            'sources': '', 'chunk_count': 0,
                            'retrieval_pass': '', 'answer_pass': '', 'source_pass': '',
                            'memo': f'오류: {exc}'})
    output = ROOT / 'results' / 'rag_quality_results.csv'
    output.parent.mkdir(exist_ok=True)
    with output.open('w', newline='', encoding='utf-8-sig') as fp:
        writer = csv.DictWriter(fp, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    print('\n테스트 결과 저장:', output)
    print('CSV의 *_pass 항목은 원본 PDF와 비교하여 수동 평가하세요.')

if __name__ == '__main__':
    run_tests()
