"""n8n Webhook POST 테스트. test 모드는 매 호출 전 Listen for test event 필요."""
import argparse
import os
import requests

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", type=int, default=1)
    parser.add_argument("--base-url", default=os.getenv("N8N_BASE_URL", "http://localhost:5678"))
    parser.add_argument("--path", default=os.getenv("WEBHOOK_PATH", "api/test"))
    parser.add_argument("--mode", choices=["test", "production"], default=os.getenv("WEBHOOK_MODE", "test"))
    args = parser.parse_args()
    prefix = "webhook-test" if args.mode == "test" else "webhook"
    url = f"{args.base_url.rstrip('/')}/{prefix}/{args.path.lstrip('/')}"
    print("POST", url, "id=", args.id)
    try:
        response = requests.post(url, json={"id": args.id, "userId": 1}, timeout=30)
        print("HTTP status:", response.status_code)
        try:
            print("JSON response:", repr(response.text))
        except ValueError:
            print("Response text:", response.text[:2000])
        response.raise_for_status()
    except requests.RequestException as exc:
        raise SystemExit(f"요청 실패: {exc}") from exc

if __name__ == "__main__":
    main()

# https://sps07040.app.n8n.cloud/webhook-test/api/test