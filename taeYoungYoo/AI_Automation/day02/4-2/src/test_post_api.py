"""POST API 직접 호출 테스트."""
import json
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
body = json.loads((ROOT / "data" / "request_body.json").read_text(encoding="utf-8"))
url = "https://jsonplaceholder.typicode.com/posts"
try:
    response = requests.post(url, json=body, timeout=20)
    print("Status:", response.status_code)
    response.raise_for_status()
    result = response.json()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    assert result.get("title") == body["title"]
    assert result.get("userId") == body["userId"]
    print("POST 응답 검증 완료 (영구 저장은 되지 않음)")
except (requests.RequestException, ValueError, AssertionError) as exc:
    print("요청 또는 검증 실패:", exc)
    raise SystemExit(1)
