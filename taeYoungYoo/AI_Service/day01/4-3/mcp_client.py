import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def print_tool_result(tool_name, result):
    """MCP Tool 실행 결과 출력"""
    print(f"\n=== {tool_name} 실행 결과 ===")
    print("isError:", result.isError)
    for item in result.content:
        if item.type == "text":
            print("Result:", item.text)
        else:
            print("Content:", item)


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

            sum_result = await session.call_tool(
                "calculate_sum", arguments={"a": 10, "b": 20}
            )
            print_tool_result("calculate_sum", sum_result)

            multiply_result = await session.call_tool(
                "multiply", arguments={"a": 10, "b": 20}
            )
            print_tool_result("multiply", multiply_result)
            print("\nCalculator Tool 호출 완료!")


if __name__ == "__main__":
    asyncio.run(main())
