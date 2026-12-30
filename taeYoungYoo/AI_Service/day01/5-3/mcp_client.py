import asyncio
import json
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent

def parse_tool_result(result) -> dict:
    if result.isError:
        messages = [item.text for item in result.content if item.type == "text"]
        return {"status": "error", "error": " / ".join(messages) or "MCP Tool 실행 오류"}
    if result.structuredContent is not None:
        data = result.structuredContent
        if isinstance(data, dict) and set(data) == {"result"} and isinstance(data["result"], dict):
            return data["result"]
        return data
    for item in result.content:
        if item.type == "text":
            try:
                data = json.loads(item.text)
                return data if isinstance(data, dict) else {"status": "success", "result": data}
            except json.JSONDecodeError:
                return {"status": "success", "result": item.text}
    return {"status": "error", "error": "Tool 결과를 해석할 수 없습니다."}

async def execute_tool(session, name: str, arguments: dict) -> dict:
    print(f"\n[Tool 호출] {name}: {arguments}")
    try:
        result = await session.call_tool(name, arguments=arguments)
        data = parse_tool_result(result)
    except Exception as exc:
        data = {"status": "error", "tool": name, "error": str(exc)}
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return data

async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(BASE_DIR / "mcp_server.py")], cwd=str(BASE_DIR))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("MCP Server 연결 성공")
            tools = await session.list_tools()
            print("등록된 Tool:", [tool.name for tool in tools.tools])
            await execute_tool(session, "calculator_tool", {"a": 10, "b": 5, "operation": "mul"})
            product = await execute_tool(session, "product_lookup_tool", {"product_id": "P001"})
            await execute_tool(session, "document_search_tool", {"query": "무선 마우스", "top_k": 3})
            if product.get("status") == "success":
                calculation = await execute_tool(session, "calculator_tool", {"a": product["price"], "b": 1.1, "operation": "mul"})
                if calculation.get("status") == "success":
                    print("Tool Chaining 결과:", round(calculation["result"]), "원")
            await execute_tool(session, "product_lookup_tool", {"product_id": "P999"})
            await execute_tool(session, "calculator_tool", {"a": 10, "b": 0, "operation": "div"})

if __name__ == "__main__":
    asyncio.run(main())
