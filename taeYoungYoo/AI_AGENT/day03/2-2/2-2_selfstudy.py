
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# =====================================================
# STEP 1. State 데이터 구조 정의
# =====================================================

class AgentState(TypedDict):
    question: str
    answer: str

print("\n===== STEP 1. State 정의 =====")
print("AgentState:", AgentState) # <class '__main__.AgentState'>
print("필드 정보:", AgentState.__annotations__) # {'question': <class 'str'>, 'answer': <class 'str'>}


# =====================================================
# STEP 2. 노드 함수 정의
# =====================================================

def hello_node(state: AgentState) -> dict[str, str]:

    print("\n[hello_node 함수 진입]")
    print("전달받은 State:", state)

    question = state["question"]
    print("추출한 question:", question)

    answer = f"입력한 질문: {question}"
    print("생성한 answer:", answer)

    result = {"answer": answer}
    print("노드 반환값:", result)

    return result


# answer = LLM(f"입력한 질문: {question}")

print("\n===== STEP 2. 노드 함수 정의 완료 =====")
print("함수 객체:", hello_node) # <function hello_node at 0x000001CD91E3FB00>


# =====================================================
# STEP 3. StateGraph 객체 생성
# =====================================================

print("\n===== STEP 3. 그래프 생성 =====")

builder = StateGraph(AgentState)

print("builder 객체:", builder) # <langgraph.graph.state.StateGraph object at 0x000001CD95FEA3C0>
print("builder 타입:", type(builder)) # <class 'langgraph.graph.state.StateGraph'>


# =====================================================
# STEP 4. 그래프에 노드 등록
# =====================================================

print("\n===== STEP 4. 노드 등록 =====")

builder.add_node("hello", hello_node)

print("등록된 노드:", builder.nodes) # {'hello': StateNodeSpec(runnable=hello(tags=None, recurse=True, explode_args=False, func_accepts={}), metadata=None, input_schema=<class '__main__.AgentState'>, retry_policy=None, cache_policy=None, is_error_handler=False, error_handler_node=None, ends=(),defer=False, timeout=None, trace_policy=None)}


# =====================================================
# STEP 5. 노드 간 Edge 연결
# =====================================================

print("\n===== STEP 5. Edge 연결 =====")

builder.add_edge(START, "hello")
builder.add_edge("hello", END)

print("등록된 Edge:", builder.edges) # 등록된 Edge: {('__start__', 'hello'), ('hello', '__end__')}


# =====================================================
# STEP 6. 그래프 컴파일
# =====================================================

print("\n===== STEP 6. 그래프 컴파일 =====")

graph = builder.compile()

print("컴파일된 그래프:", graph) #  <langgraph.graph.state.CompiledStateGraph object at 0x000001CD979C4D70>
print("컴파일된 그래프 타입:", type(graph)) # <class 'langgraph.graph.state.CompiledStateGraph'>


# =====================================================
# STEP 7. 초기 State 생성
# =====================================================

print("\n===== STEP 7. 초기 State 생성 =====")

initial_state = {
    "question": "AI Agent란?",
    "answer": ""
}

print("초기 State:", initial_state) # 초기 State: {'question': 'AI Agent란?', 'answer': ''}


# =====================================================
# STEP 8. 그래프 실행
# =====================================================

print("\n===== STEP 8. 그래프 실행 =====")

final_state = graph.invoke(initial_state)
# [hello_node 함수 진입]
# 전달받은 State: {'question': 'AI Agent란?', 'answer':''}
# 추출한 question: AI Agent란?
# 생성한 answer: 입력한 질문: AI Agent란?
# 노드 반환값: {'answer': '입력한 질문: AI Agent란?'}

print("\n===== STEP 9. 최종 State =====")
print(final_state)
# {'question': 'AI Agent란?', 'answer': '입력한 질문: AI Agent란?'}
