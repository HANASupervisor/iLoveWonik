import json

def extract_observation(result) -> dict:
    if result.isError:
        messages = [block.text for block in result.content if block.type == "text"]
        raise RuntimeError("MCP Tool 실행 오류: " + "\n".join(messages))
    structured = getattr(result, "structuredContent", None)
    if structured is not None:
        return {"type": "structured", "data": structured}
    contents = []
    for block in result.content:
        if block.type == "text":
            contents.append({"type": "text", "text": block.text})
        else:
            contents.append({"type": block.type, "description": "비텍스트 MCP 결과"})
    return {"type": "content", "data": contents}

async def execute_selected_tool(session, selection: dict) -> dict:
    tool_name, arguments = selection["tool_name"], selection["arguments"]
    if not tool_name:
        raise ValueError("실행할 Tool이 선택되지 않았습니다.")
    print("\n[MCP Tool Execution]")
    print("Tool Name:", tool_name)
    print("Arguments:", arguments)
    result = await session.call_tool(tool_name, arguments=arguments)
    observation = extract_observation(result)
    print("\n[Observation]")
    print(json.dumps(observation, ensure_ascii=False, indent=2))
    return observation
