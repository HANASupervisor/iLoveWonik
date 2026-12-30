# 모델 다운로드
ollama pull llama3
# 모델 실행하기(대화 시작)
ollama run llama3
# 설치된 모델 목록 확인
ollama list
# 실행 중인 모델 중지
ctrl + d

Rag에서 Document 역할을 설명할수 있다.

chunk size가 너무 작거나 클때의 문제점을 비교할수 있다.
Overlap이 필요한 이유를 설명할수 있다.
python 코드로 문서를  chunk단위로 분할할 수 있다.


학습 흐름
document 긴문서를 그대로 넣을수 없어서 chunking 을 하고 chunk를 여러개로 나눈 상태에서 이 chunk들을 overlap해서 살짝씩 겹치게해서 문맥을 최대한 유지한다.


적절한 chunk size를 설정하는것은 LLM성능을 올리는것에 매우 중요하다

overlap을 하면 문맥이 유지되어 의미 이해가 쉬움 문장 경계로 인한 정보 손실이 감소

단점: chunk 수가 증가하여 저장 공간이 늘어남.
embedding과 검색 시간이 추가로 소요됨. 
너무 크게 설정하면 중복 내용이 많아질 수 있음.
chunk size = 200~500
overlap = 50 ~ 100

overlap을 안하면 불완전한 답변이 생성됨 이런 문제가 발생하는 이유
하나의 문장이 여러 chunk로 나뉘면서 앞뒤 내용이 연결되지않는다.
질문과 관련된 정보가 서로 다른 chunk에 나뉘어 있어 일부만 검색된다.


sentence transformer를 통해 청킹한 텍스트를 벡터로 반환할수 있다. 그리고 변환된 벡터를 벡터db에 저장해야함.

파이토치에 sentence transformer 패키지 이용하면됨












