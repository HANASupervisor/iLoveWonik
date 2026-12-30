import sys
from pathlib import Path
from contextlib import asynccontextmanager
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = str(Path(__file__).resolve().with_name("mcp_server.py"))

@asynccontextmanager
async def open_mcp_session():
    params = StdioServerParameters(command=sys.executable, args=[SERVER])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            yield session

async def get_tools(session):
    result = await session.list_tools()
    return [
        {"name": tool.name, "description": tool.description or "",
         "input_schema": tool.inputSchema}
        for tool in result.tools
    ]
