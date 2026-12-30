
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# =====================================================
# STEP 1. State 데이터 구조 정의
# =====================================================

class AgentState(TypedDict):
    question: str
    answer: str

print("\n===== STEP 1. State 구조 정의 =====")
print("State 필드:", AgentState.__annotations__)
# __annotations__은 파이썬에서 클래스나 함수에 선언된 타입 힌트(Type Hint) 정보를 딕셔너리 형태로 저장하는 특수 속성
# State 필드: 
# {
#     'question': <class 'str'>, 
#     'answer': <class 'str'>
# }

# =====================================================
# STEP 2. 첫 번째 노드 함수 정의 (변경 전)
# =====================================================

def original_node(state: AgentState) -> dict[str, str]:

    print("\n[original_node 실행]")
    print("입력 State:", state)

    question = state["question"]
    answer = f"입력한 질문: {question}"

    print("생성된 answer:", answer)

    return {"answer": answer}


# =====================================================
# STEP 3. 두 번째 노드 함수 정의 (변경 후)
# =====================================================

def modified_node(state: AgentState) -> dict[str, str]:

    print("\n[modified_node 실행]")
    print("입력 State:", state)

    question = state["question"]
    answer = f"안녕하세요! '{question}' 질문을 받았습니다."

    print("생성된 answer:", answer)

    return {"answer": answer}


# =====================================================
# STEP 4. 초기 State 생성
# =====================================================

print("\n===== STEP 4. 초기 State 생성 =====")

question = "LangGraph란?"

initial_state = {
    "question": question,
    "answer": ""
}

print("초기 State:", initial_state)


# =====================================================
# STEP 5. 첫 번째 그래프 생성
# =====================================================

print("\n===== STEP 5. 첫 번째 그래프 생성 =====")

original_builder = StateGraph(AgentState)

# original_node 등록
original_builder.add_node("hello", original_node)

# Edge 연결
original_builder.add_edge(START, "hello")
original_builder.add_edge("hello", END)

print("등록된 노드:", original_builder.nodes) # {'hello': StateNodeSpec(runnable=hello(tags=None, recurse=True, explode_args=False, func_accepts={}), 
                                            # metadata=None, input_schema=<class '__main__.AgentState'>, retry_policy=None, 
                                            # cache_policy=None, is_error_handler=False, error_handler_node=None, ends=(),defer=False, timeout=None, trace_policy=None)}
print("등록된 Edge:", original_builder.edges) # {('__start__', 'hello'), ('hello', '__end__')}


# =====================================================
# STEP 6. 첫 번째 그래프 컴파일 및 실행
# =====================================================

print("\n===== STEP 6. 첫 번째 그래프 실행 =====")

original_graph = original_builder.compile()

original_result = original_graph.invoke(initial_state.copy())
# 입력 State: {'question': 'LangGraph란?', 'answer': ''}
# 생성된 answer: 입력한 질문: LangGraph란?

print("첫 번째 그래프 최종 State:", original_result)
# 첫 번째 그래프 최종 State: {'question': 'LangGraph란?', 'answer': '입력한 질문: LangGraph란?'}

# =====================================================
# STEP 7. 두 번째 그래프 생성
# =====================================================

print("\n===== STEP 7. 두 번째 그래프 생성 =====")

modified_builder = StateGraph(AgentState)

# modified_node 등록
modified_builder.add_node("hello", modified_node)

# Edge 연결
modified_builder.add_edge(START, "hello")
modified_builder.add_edge("hello", END)

print("등록된 노드:", modified_builder.nodes)
print("등록된 Edge:", modified_builder.edges)


# =====================================================
# STEP 8. 두 번째 그래프 컴파일 및 실행
# =====================================================

print("\n===== STEP 8. 두 번째 그래프 실행 =====")

modified_graph = modified_builder.compile()

modified_result = modified_graph.invoke(initial_state.copy())

print("두 번째 그래프 최종 State:", modified_result)


# =====================================================
# STEP 9. 두 그래프의 실행 결과 비교
# =====================================================

print("\n===== STEP 9. 실행 결과 비교 =====")

print("질문:", question)

print("변경 전:", original_result["answer"]) # 변경 전: 입력한 질문: LangGraph란?
print("변경 후:", modified_result["answer"]) # 변경 후: 안녕하세요! 'LangGraph란?' 질문을 받았습니다.

print(
    "question 유지:",
    original_result["question"]
    == modified_result["question"]
    == question
)
# question 유지: True

print(
    "answer 변경:",
    original_result["answer"]
    != modified_result["answer"]
)
# answer 변경: True