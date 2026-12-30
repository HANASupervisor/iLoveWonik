"""n8n Webhook -> HTTP Request -> Respond to Webhook 테스트."""
import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# https://sps07040.app.n8n.cloud/webhook-test/post-test
base = os.getenv("N8N_BASE_URL", "https://sps07040.app.n8n.cloud").rstrip("/")
path = os.getenv("WEBHOOK_PATH", "post-test").strip("/")
# url = f"{base}/webhook-test/{path}"
url = "https://sps07040.app.n8n.cloud/webhook-test/post-test"
body = {"title": "Webhook에서 전달한 제목", "body": "Webhook에서 전달한 내용", "userId": 3}
try:
    response = requests.post(url, json=body, timeout=30)
    print("Status:", response.status_code)
    print(json.dumps(repr(response.text), ensure_ascii=False, indent=2))
    response.raise_for_status()
except (requests.RequestException, ValueError) as exc:
    print("n8n에서 Webhook의 Listen for test event를 먼저 실행하세요.")
    print("호출 실패:", exc)
    raise SystemExit(1)

