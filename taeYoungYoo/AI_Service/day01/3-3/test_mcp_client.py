"""MCP Tool Metadata / Tool Execution 자동 검증."""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent


def get_text(result):
    if result.isError:
        raise RuntimeError(f"Tool 실행 오류: {result.content}")
    return "\n".join(block.text for block in result.content if block.type == "text")


async def main():
    with (ROOT / "expected_results" / "tool_metadata_results.json").open(encoding="utf-8") as f:
        expected = json.load(f)

    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "mcp_server.py")])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("[STEP 1] MCP Server 연결 성공")

            response = await session.list_tools()
            tools = {tool.name: tool for tool in response.tools}
            print("[STEP 2] Tool 목록:", ", ".join(sorted(tools)))
            assert "hello" in tools, "hello Tool이 없습니다."
            assert "calculate" in tools, "calculate Tool이 없습니다."
            assert "calculator" not in tools, "이전 공개 Tool Name이 남아 있습니다."

            tool = tools["calculate"]
            description = tool.description or ""
            for keyword in expected["description_keywords"]:
                assert keyword in description, f"Description 누락: {keyword}"
            properties = tool.inputSchema.get("properties", {})
            assert set(expected["parameters"]).issubset(properties), "입력 Parameter가 누락되었습니다."
            print("[PASS] Tool Name / Description / Parameters 확인")
            print("[INFO] 공개 Tool Name: calculate / Python 함수명: calculator")

            hello_result = await session.call_tool("hello", arguments={"name": "홍길동"})
            assert get_text(hello_result) == "안녕하세요, 홍길동님!"
            print("[PASS] hello Tool 유지 확인")

            for index, case in enumerate(expected["cases"], 1):
                result = await session.call_tool("calculate", arguments=case["arguments"])
                actual = get_text(result)
                assert actual == case["expected_text"], f"Case {index}: {actual!r}"
                print(f"[PASS] calculate 테스트 {index}: {actual}")

            old = await session.call_tool("calculator", arguments={"a": 10, "b": 5, "operator": "+"})
            assert old.isError, "이전 Tool Name 호출은 실패해야 합니다."
            print("[PASS] 이전 Tool Name calculator 호출 실패 확인")
            print("\n모든 테스트 통과")


if __name__ == "__main__":
    asyncio.run(main())
