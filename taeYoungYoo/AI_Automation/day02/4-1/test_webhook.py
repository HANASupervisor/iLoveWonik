import os
import requests

WEBHOOK_URL = os.getenv("WEBHOOK_URL", "https://sps07040.app.n8n.cloud/webhook-test/get-post")


def main():
    response = requests.get(WEBHOOK_URL, timeout=30)
    print("HTTP status:", response.status_code)
    response.raise_for_status()
    print(print(repr(response.text)))


if __name__ == "__main__":
    main()
