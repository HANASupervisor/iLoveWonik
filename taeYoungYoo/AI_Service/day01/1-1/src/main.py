from src.agent import run_agent

if __name__ == "__main__":
    for question in ["125 곱하기 30은 얼마인가요?", "25 더하기 17은 얼마인가요?"]:
        print("\n[사용자 질문]", question)
        try:
            run_agent(question)
        except Exception as exc:
            print("[실행 오류]", exc)
