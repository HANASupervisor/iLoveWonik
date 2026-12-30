import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER_PATH = Path(__file__).resolve().parent / 'mcp_server.py'

async def discover_tools():
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER_PATH)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.list_tools()
            return [{'name': t.name, 'description': t.description or '', 'parameters': t.inputSchema} for t in result.tools]

if __name__ == '__main__':
    import asyncio, json
    print(json.dumps(asyncio.run(discover_tools()), ensure_ascii=False, indent=2))
