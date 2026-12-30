import asyncio
import json
from mcp_client import discover_tools
from tool_selection import select_tool

async def main():
    print('=' * 55)
    print('Part 6 - Mini 실습 ②: LLM Tool Selection 구현')
    print('=' * 55)
    print('\n[STEP 1] MCP Tool Discovery')
    tools = await discover_tools()
    print(f'등록된 Tool 개수: {len(tools)}')
    for tool in tools:
        print('-', tool['name'])
    question = input('\n질문을 입력하세요: ').strip()
    if not question:
        print('질문이 비어 있습니다.')
        return
    try:
        selection = await asyncio.to_thread(select_tool, question, tools)
    except Exception as exc:
        print(f'[Tool Selection 실패] {type(exc).__name__}: {exc}')
        return
    print('\n[검증된 Tool Selection 결과]')
    print(json.dumps(selection, ensure_ascii=False, indent=2))
    print('\n※ 이번 실습에서는 Tool을 실제 실행하지 않습니다.')

if __name__ == '__main__':
    asyncio.run(main())
