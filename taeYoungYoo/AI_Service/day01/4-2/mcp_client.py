import asyncio
import sys
import json
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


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

            result = await session.list_tools()
            print("\n=== MCP Tool 목록 ===")
            print(f"조회된 Tool 개수: {len(result.tools)}")

            for index, tool in enumerate(result.tools, start=1):
                print(f"\n[{index}] Tool 정보")
                print("Name:", tool.name)
                print("Description:", tool.description)
                print("Input Schema:")
                print(json.dumps(tool.inputSchema, indent=2, ensure_ascii=False))

            print("\nTool Discovery 완료!")


if __name__ == "__main__":
    asyncio.run(main())
