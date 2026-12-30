import asyncio
import json

import requests

from mcp_client import discover_tools
from ollama_client import call_ollama


async def main():
    print("=" * 50)
    print("Part 6 - Mini 실습 ①")
    print("Ollama와 MCP Client 연결")
    print("=" * 50)

    print("\n[STEP 1] MCP Server 연결")
    tools = await discover_tools()

    print("\n[STEP 2] Tool Discovery 결과")
    print(json.dumps(tools, ensure_ascii=False, indent=2))

    print("\n[STEP 3] Ollama 연결 테스트")
    prompt = (
        "당신은 AI Agent 교육을 위한 AI Assistant입니다. "
        "MCP가 무엇인지 초보 개발자에게 한 문장으로 설명해 주세요."
    )
    try:
        answer = await asyncio.to_thread(call_ollama, prompt)
        print("\n[Ollama 응답]")
        print(answer)
    except requests.RequestException as error:
        print(f"\n[Ollama 호출 오류] {error}")
        return

    print("\n[STEP 4] 실습 결과 확인")
    print(f"등록된 Tool 개수: {len(tools)}")
    for tool in tools:
        print(f"- {tool['name']}")
    print("\nMini 실습 ① 실행 완료")


if __name__ == "__main__":
    asyncio.run(main())
