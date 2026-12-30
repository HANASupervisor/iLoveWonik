"""Mini 5: Test routing against four questions."""
from AI_AGENT.day02.Part6.Part6.agent.pipeline import run_agent
QUESTIONS=['123 + 456은 얼마인가요?','지금 몇 시인가요?','P002 제품 정보를 알려주세요.','P999 제품 정보를 알려주세요.']
EXPECTED=['calculator','get_current_time','get_product','get_product']
if __name__=='__main__':
    for i,(question,expected) in enumerate(zip(QUESTIONS,EXPECTED),1):
        result=run_agent(question)
        selected=[t['name'] for t in result['selected_tools']]
        print(f'\n[{i}] {question}')
        print('예상:',expected,'/ 선택:',selected,'/ Routing 일치:',expected in selected)
        print('실행 결과:',result['executions'])
        print('최종 답변:',result['answer'])
