"""Optional smoke test for slide 22; start listening for a test event in n8n first."""
import json
import os
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent
PAYLOAD = json.loads((ROOT / "data" / "sample_request.json").read_text(encoding="utf-8"))
URL = os.getenv("WEBHOOK_TEST_URL", "https://sps07040.app.n8n.cloud/webhook-test/27cfabf8-00dd-4ee7-9688-3bd39884064e")

try:
    response = requests.post(URL, json=PAYLOAD, timeout=10)
    print("Status Code:", response.status_code)
    print("Response:", response.text)
    response.raise_for_status()
except requests.RequestException as exc:
    raise SystemExit(f"HTTP 요청 실패: {exc}") from exc
