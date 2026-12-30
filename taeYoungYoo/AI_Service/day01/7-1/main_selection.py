import asyncio
import json
from mcp_client import discover_tools
from tool_selection import select_tool

async def main():
    print("Part 6 - Mini 실습 ②: LLM Tool Selection")
    tools = await discover_tools()
    question = input("질문을 입력하세요: ").strip()
    if not question:
        print("질문이 비어 있습니다.")
        return
    selection = await asyncio.to_thread(select_tool, question, tools)
    print(json.dumps(selection, ensure_ascii=False, indent=2))
    print("※ Tool 실행은 Mini 실습 ③에서 진행합니다.")

if __name__ == "__main__":
    asyncio.run(main())
