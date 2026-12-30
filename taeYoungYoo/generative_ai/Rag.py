# 사용자의 질문 -> 문서를 검색 -> 관련 문서만 선택(Top-K Sampling) -> LLM에게 전달

# 회사 문서에서 출장비 규정을 찾아 관련 내용을 검색합니다. 


from ollama import Chat

# 사용자 질문
question = '우리 회사의 국내 출장비는 얼마인가요?'

# 2. 일반 LLM 호출
response = chat(
        model = 'llama3.2',
        messages = [
            {
                "role": 'user',
                "content": question
                }
            ]
        )

# 3. 답변 출력
answer = response['message']['content']

print("Question")
print(question)

print('LLM Answer:')
print(answer)

# classic Rag, Graph Rag, Agentic Rag, Hybrid Rag, Other Rag
# Ollama, vLLM, SGLang을 이용해서 LLM 환경 구축한다.



