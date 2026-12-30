"""교육용 Mock API: 표준 라이브러리만 사용합니다."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json

PAYLOAD = {"response": {"body": {"items": {"item": [{
    "regId": "12A20100", "tmFc": "20261020 0600", "wfKor": "맑음",
    "ta": "18", "ws": "3.2", "unusedField": "불필요한 데이터"
}]}}}}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split('?')[0] != '/api/forecast':
            self.send_error(404, 'Not Found')
            return
        body = json.dumps(PAYLOAD, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    print('Mock API: http://localhost:8000/api/forecast')
    ThreadingHTTPServer(('0.0.0.0', 8000), Handler).serve_forever()
