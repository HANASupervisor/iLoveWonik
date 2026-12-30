import argparse
import json
from pathlib import Path
import requests

parser = argparse.ArgumentParser(description="n8n Webhook 고객 문의 테스트")
parser.add_argument("--url", default="https://sps07040.app.n8n.cloud/webhook-test/customer-inquiry")
parser.add_argument("--data", default=str(Path(__file__).resolve().parents[1] / "data/customer_inquiry_02.json"))
args = parser.parse_args()
payload = json.loads(Path(args.data).read_text(encoding="utf-8"))
try:
    response = requests.post(args.url, json=payload, timeout=20)
    print("HTTP 상태:", response.status_code)
    print("응답:", response.text[:2000])
    response.raise_for_status()
except requests.RequestException as exc:
    print("요청 실패:", exc)
    raise SystemExit(1)
print("Webhook 요청 성공. 생성된 Prompt는 n8n의 Set Prompt 노드 Output에서 확인하세요.")
