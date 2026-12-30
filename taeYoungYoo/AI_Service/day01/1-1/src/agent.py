import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from src.tools import calculator
from src.tool_definitions import TOOLS

load_dotenv()

TOOL_REGISTRY = {"calculator": calculator}


def run_agent(question: str) -> str:
    client = OpenAI(
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
        api_key=os.getenv("OLLAMA_API_KEY", "ollama"),
    )
    model = os.getenv("OLLAMA_MODEL", "llama3.2:latest")
    messages = [
        {"role": "system", "content": "당신은 계산 도우미입니다. 계산 요청에는 calculator 도구를 사용하고 결과를 한국어로 답하세요."},
        {"role": "user", "content": question},
    ]
    for turn in range(3):
        response = client.chat.completions.create(
            model=model, messages=messages, tools=TOOLS, tool_choice="auto"
        )
        message = response.choices[0].message
        if not message.tool_calls:
            answer = message.content or "답변을 생성하지 못했습니다."
            print("[최종 답변]", answer)
            return answer
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls:
            name = call.function.name
            print("[Tool 선택]", name)
            print("[Tool Arguments]", call.function.arguments)
            try:
                args = json.loads(call.function.arguments)
                if not isinstance(args, dict):
                    raise ValueError("인자는 JSON 객체여야 합니다.")
                fn = TOOL_REGISTRY.get(name)
                if fn is None:
                    raise ValueError(f"등록되지 않은 Tool: {name}")
                result = fn(**args)
                payload = {"result": result}
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                payload = {"error": str(exc)}
            print("[Tool Result]", payload)
            messages.append({
                "role": "tool", "tool_call_id": call.id,
                "name": name, "content": json.dumps(payload, ensure_ascii=False)
            })
    raise RuntimeError("Tool 호출 반복 횟수를 초과했습니다.")
