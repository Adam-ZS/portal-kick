import http.server
import os
import sys

PORT = int(os.environ.get('PORT', 8080))
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIR, **kw)

    def log_message(self, fmt, *a):
        sys.stderr.write(f"[portal-kick] {fmt%a}\n")

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        super().end_headers()

if __name__ == '__main__':
    httpd = http.server.HTTPServer(('0.0.0.0', PORT), Handler)
    sys.stderr.write(f"[portal-kick] listening on 0.0.0.0:{PORT}\n")
    sys.stderr.flush()
    httpd.serve_forever()
