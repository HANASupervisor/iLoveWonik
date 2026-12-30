"""MCP Client를 통한 Tool Discovery 및 Tool Execution 검증."""
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER_PATH = Path(__file__).resolve().parent / "mcp_server.py"

async def main():
    print("=" * 55)
    print("Part 3 - MCP Server 실행 결과 확인")
    print("=" * 55)
    server_params = StdioServerParameters(command=sys.executable, args=[str(SERVER_PATH)])
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            print("\n[STEP 1] MCP Server 연결")
            await session.initialize()
            print("MCP Server 연결 성공")
            print("\n[STEP 2] Tool 목록 조회")
            tools_result = await session.list_tools()
            tool_names = []
            for tool in tools_result.tools:
                tool_names.append(tool.name)
                print(f"Tool Name : {tool.name}")
                print(f"Description : {tool.description}")
                print(f"Input Schema : {tool.inputSchema}")
                print("-" * 40)
            if "hello" not in tool_names:
                raise RuntimeError("hello Tool이 등록되지 않았습니다.")
            print("hello Tool 등록 확인 완료")
            print("\n[STEP 3] hello Tool 실행")
            result = await session.call_tool("hello", arguments={"name": "홍길동"})
            if result.isError:
                raise RuntimeError(f"Tool 실행 오류: {result.content}")
            print("\n[STEP 4] Tool 실행 결과")
            result_texts = []
            for content in result.content:
                if content.type == "text":
                    print(content.text)
                    result_texts.append(content.text)
            expected = "안녕하세요, 홍길동님!"
            if expected in result_texts:
                print("\n[PASS] 정상 실행 확인")
            else:
                raise AssertionError("Tool 실행 결과가 예상과 다릅니다.")

if __name__ == "__main__":
    asyncio.run(main())
