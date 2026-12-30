import json
from pathlib import Path
from urllib.request import Request, urlopen

url = 'http://localhost:5678/webhook-test/forecast-request'
body = (Path(__file__).parent / 'webhook_input.json').read_bytes()
request = Request(url, data=body, headers={'Content-Type':'application/json; charset=utf-8'}, method='POST')
try:
    with urlopen(request, timeout=15) as response:
        print('HTTP', response.status)
        print(response.read().decode('utf-8'))
except Exception as exc:
    print('Webhook 요청 실패:', exc)
    print('n8n Webhook의 Listen for test event 실행 여부와 URL을 확인하세요.')
