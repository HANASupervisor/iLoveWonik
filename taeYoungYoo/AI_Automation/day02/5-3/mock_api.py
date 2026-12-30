from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        if p.path != '/api/forecast':
            self.send_error(404, 'Unknown endpoint')
            return
        reg_id = parse_qs(p.query).get('regId', ['12A20100'])[0]
        data = {'response': {'body': {'items': {'item': [{'regId': reg_id, 'tmFc': '20261020 0600', 'wfKor': '맑음', 'ta': '18', 'ws': '3.2'}]}}}}
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    server = ThreadingHTTPServer(('0.0.0.0', 8000), Handler)
    print('Mock API: http://localhost:8000/api/forecast?regId=12A20100')
    server.serve_forever()
