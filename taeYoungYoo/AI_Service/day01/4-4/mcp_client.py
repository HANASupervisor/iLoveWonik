import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def print_tool_result(tool_name, result):
    """MCP Tool 실행 결과 출력."""
    print(f"\n=== {tool_name} 실행 결과 ===")
    print("isError:", result.isError)
    for item in result.content:
        if item.type == "text":
            print("Result:", item.text)
        else:
            print("Content:", item)


async def call_tool_safely(session, tool_name, arguments):
    """Tool 오류 결과와 Python 예외를 모두 처리."""
    try:
        result = await session.call_tool(tool_name, arguments=arguments)
        if result.isError:
            print(f"\n[Tool 실행 오류] {tool_name}")
            for item in result.content:
                if item.type == "text":
                    print("Error:", item.text)
                else:
                    print("Error Content:", item)
            return None
        print_tool_result(tool_name, result)
        return result
    except Exception as e:
        print(f"\n[Tool 호출 실패] {tool_name}")
        print("Exception Type:", type(e).__name__)
        print("Error:", str(e))
        return None


async def main():
    server_path = Path(__file__).resolve().parent / "mcp_server.py"
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)],
    )
    print("MCP Server 연결 시작...")
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            print("MCP Server 연결 완료!")
            print("MCP Session 초기화 완료!")
            tools = await session.list_tools()
            print("\n=== MCP Tool 목록 ===")
            for tool in tools.tools:
                print(tool.name, "-", tool.description)
            print("\n[TEST 1] 정상 Tool 호출")
            await call_tool_safely(session, "calculate_sum", {"a": 10, "b": 20})
            print("\n[TEST 2] 잘못된 Tool 이름 호출")
            await call_tool_safely(session, "unknown_tool", {})
            print("\n[TEST 3] 오류 처리 후 정상 Tool 호출")
            await call_tool_safely(session, "multiply", {"a": 10, "b": 20})
            print("\n모든 Tool 호출 테스트 완료!")


if __name__ == "__main__":
    asyncio.run(main())
