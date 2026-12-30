import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent
SERVER_PATH = BASE_DIR / "mcp_server.py"


async def discover_tools() -> list[dict]:
    """MCP Server 연결, Tool Discovery 및 Metadata 반환."""
    print("\n[MCP Client] 연결 시작")
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("[MCP Client] 연결 성공")
            result = await session.list_tools()
            tools_metadata = []
            print("\n[등록된 Tool 목록]")
            for tool in result.tools:
                print(f"\nTool Name: {tool.name}")
                print(f"Description: {tool.description}")
                print("Input Schema:")
                print(json.dumps(tool.inputSchema, ensure_ascii=False, indent=2))
                tools_metadata.append({
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema,
                })
            return tools_metadata


if __name__ == "__main__":
    tools = asyncio.run(discover_tools())
    print(f"\n총 {len(tools)}개 Tool 조회")
