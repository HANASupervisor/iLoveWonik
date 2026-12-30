import argparse, json, pathlib, requests
p=argparse.ArgumentParser(description="Send customer inquiry to n8n Webhook")
p.add_argument("--data",default="../data/customer_inquiry_01.json")
p.add_argument("--url",default="http://localhost:5678/webhook-test/customer-inquiry")
a=p.parse_args()
payload=json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
try:
 r=requests.post(a.url,json=payload,timeout=150)
 print("HTTP",r.status_code)
 print(r.text[:4000])
 r.raise_for_status()
except requests.RequestException as exc:
 print("요청 실패:",exc)
 raise SystemExit(1)
