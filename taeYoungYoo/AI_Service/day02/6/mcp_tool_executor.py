async def execute_tool(session, tool_name: str, arguments: dict) -> dict:
    result = await session.call_tool(tool_name, arguments)
    if result.isError:
        raise RuntimeError(f"Tool 실행 실패: {result.content}")
    return {
        "tool_name": tool_name,
        "arguments": arguments,
        "content": [getattr(item, "text", str(item)) for item in result.content],
    }
