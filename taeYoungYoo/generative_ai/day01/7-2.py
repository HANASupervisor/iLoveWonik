import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "llama3.2",
    "prompt": "생성형 AI란 무엇인가요?",
    "stream": False
}

response = requests.post(
    url,
    json=data
)

result = response.json()

print(result["response"])