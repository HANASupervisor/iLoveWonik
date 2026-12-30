import asyncio
import json
from mcp_client import discover_tools
from ollama_client import call_ollama

async def main():
    print("Part 6 - Mini 실습 ①: Ollama와 MCP Client 연결")
    tools = await discover_tools()
    print(json.dumps(tools, ensure_ascii=False, indent=2))
    print("\n[Ollama 응답]")
    print(await asyncio.to_thread(call_ollama, "MCP를 초보자에게 한 문장으로 설명해 주세요."))

if __name__ == "__main__":
    asyncio.run(main())
