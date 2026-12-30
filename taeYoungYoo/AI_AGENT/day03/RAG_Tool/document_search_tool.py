import json
from pathlib import Path
from src.tool_runner import execute_tool

if __name__ == "__main__":
    questions = json.loads((Path(__file__).parent / "data" / "questions.json").read_text(encoding="utf-8"))
    print("=== Document Search Tool ===")
    for question in questions:
        decision = {"tool": "document_search", "arguments": {"query": question}}
        print("\nQuestion:", question)
        print("Tool:", decision["tool"])
        print("Arguments:", decision["arguments"])
        print("Tool Result:", execute_tool(decision))
        print("-" * 50)
