"""Streamlit UI: streamlit run app.py"""
import streamlit as st
from agent import agent_pipeline
from llm_client import DEFAULT_MODEL

st.set_page_config(page_title="회사 규정 Q&A", page_icon="📘", layout="centered")
st.title("📘 회사 규정 Q&A Application")
st.caption("교육용 가상 회사 규정 | TF-IDF 검색 + Ollama 기반 답변")

with st.sidebar:
    st.header("설정")
    model = st.text_input("Ollama 모델", value=DEFAULT_MODEL)
    st.info("실제 회사 규정이 아닌 가상 실습 데이터입니다.")

with st.form("qa_form"):
    question = st.text_input("회사 규정에 대해 질문하세요", placeholder="예: 연차휴가는 어떻게 신청하나요?")
    submitted = st.form_submit_button("질문하기", use_container_width=True)

if submitted:
    if not question.strip():
        st.warning("질문을 입력해 주세요.")
    else:
        with st.spinner("관련 규정을 검색하고 답변을 생성하고 있습니다..."):
            try:
                result = agent_pipeline(question, model=model)
            except RuntimeError as exc:
                st.error(str(exc))
            except Exception:
                st.error("처리 중 예상하지 못한 오류가 발생했습니다. 관리자에게 문의하세요.")
            else:
                st.subheader("답변")
                st.write(result["answer"])
                with st.expander("검색 근거 (Observation)"):
                    if not result["observation"]:
                        st.write("관련 규정 없음")
                    for p in result["observation"]:
                        st.markdown(f"**{p['id']} — {p['title']}** (유사도: {p['score']:.3f})")
                        st.write(p["content"])
                with st.expander("Agent 실행 로그"):
                    st.code("\n".join(result["logs"]), language="text")
