import sys
from pathlib import Path
from contextlib import asynccontextmanager
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent
SERVER_PATH = BASE_DIR / "mcp_server.py"

@asynccontextmanager
async def connect_mcp():
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER_PATH)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            yield session

async def get_tools_metadata(session):
    result = await session.list_tools()
    return [{"name": tool.name, "description": tool.description or "",
             "parameters": tool.inputSchema} for tool in result.tools]

async def discover_tools():
    async with connect_mcp() as session:
        return await get_tools_metadata(session)
