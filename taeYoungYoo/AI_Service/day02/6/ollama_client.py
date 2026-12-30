import httpx

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "llama3.2"

async def ask_ollama(messages, format_json=False):
    payload = {"model": MODEL, "messages": messages, "stream": False,
               "options": {"temperature": 0}}
    if format_json:
        payload["format"] = "json"
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        return response.json()["message"]["content"]
