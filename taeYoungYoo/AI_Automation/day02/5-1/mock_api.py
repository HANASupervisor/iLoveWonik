from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse

DATA = {"response":{"body":{"items":{"item":[{"regId":"12A20100","tmFc":"20261020 0600","wfKor":"맑음","ta":"18","ws":"3.2","unusedField":"불필요한 데이터"}]}}}}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlparse(self.path).path != '/api/forecast':
            self.send_error(404, 'Not Found')
            return
        payload = json.dumps(DATA, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

if __name__ == '__main__':
    print('Mock API: http://localhost:8000/api/forecast')
    HTTPServer(('0.0.0.0', 8000), Handler).serve_forever()
