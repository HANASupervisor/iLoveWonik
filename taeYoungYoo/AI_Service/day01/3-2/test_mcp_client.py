"""MCP Client로 hello 및 calculator Tool을 자동 검증합니다."""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent
SERVER = ROOT / "mcp_server.py"
CASES = ROOT / "expected_results" / "calculator_results.json"


def text_from_result(result):
    if result.isError:
        raise RuntimeError(f"MCP Tool 오류: {result.content}")
    return "\n".join(block.text for block in result.content if block.type == "text")


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
    with CASES.open(encoding="utf-8") as f:
        cases = json.load(f)

    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("[STEP 1] MCP Server 연결 성공")
            response = await session.list_tools()
            names = {tool.name for tool in response.tools}
            print("[STEP 2] Tool 목록:", ", ".join(sorted(names)))
            assert {"hello", "calculator"}.issubset(names), "Tool 등록 누락"

            hello = await session.call_tool("hello", arguments={"name": "홍길동"})
            assert text_from_result(hello) == "안녕하세요, 홍길동님!"
            print("[PASS] hello Tool")

            for index, case in enumerate(cases, start=1):
                result = await session.call_tool("calculator", arguments=case["arguments"])
                actual = text_from_result(result)
                expected = case["expected_text"]
                assert actual == expected, f"case {index}: {actual!r} != {expected!r}"
                print(f"[PASS] 계산 테스트 {index}: {actual}")

            print("\n모든 테스트 통과")

if __name__ == "__main__":
    asyncio.run(main())
