#!/usr/bin/env python3
"""
EarthRanger Proxy Local
Uso: python proxy.py
Abre: http://localhost:8765/dashboard
Si usas GitHub Pages, configura el proxy remoto con una URL como
http://localhost:8765/proxy?url=
"""
import json, ssl, urllib.request, urllib.error, urllib.parse, os, mimetypes
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8765
DASHBOARD_FILE = "index.html"

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

STATIC_FILES = {
    '/logo_icf.png':  ('logo_icf.png',  'image/png'),
    '/logo_er.png':   ('logo_er.png',   'image/png'),
    '/bg_area.jpg':   ('bg_area.jpg',   'image/jpeg'),
}

class ProxyHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"  [{self.command}] {self.path[:80]}")

    def do_OPTIONS(self):
        self.send_response(200); self.cors(); self.end_headers()

    def do_GET(self):
        if self.path in ('/', '/dashboard', '/dashboard.html'):
            self.serve_file(DASHBOARD_FILE, 'text/html; charset=utf-8'); return
        if self.path in STATIC_FILES:
            fname, mime = STATIC_FILES[self.path]
            self.serve_file(fname, mime); return
        if self.path.startswith('/proxy'):
            self.handle_proxy('GET'); return
        self.send_error(404)

    def do_POST(self):
        if self.path.startswith('/proxy'):
            self.handle_proxy('POST'); return
        self.send_error(404)

    def serve_file(self, fname, mime):
        try:
            with open(fname, 'rb') as f:
                content = f.read()
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(content)))
            self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
            self.send_header('Pragma', 'no-cache')
            self.send_header('Expires', '0')
            self.cors()
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_error(404, f"Not found: {fname}")

    def handle_proxy(self, method):
        parsed = urllib.parse.urlparse(self.path)
        params = urllib.parse.parse_qs(parsed.query)
        target = params.get('url', [None])[0]
        if not target:
            self.send_error(400, 'Missing url parameter'); return
        print(f"  -> {method} {target[:90]}")
        body = None
        cl = int(self.headers.get('Content-Length', 0))
        if cl: body = self.rfile.read(cl)
        fwd = {}
        for h in ('Authorization', 'Content-Type', 'Accept'):
            v = self.headers.get(h)
            if v: fwd[h] = v
        try:
            req = urllib.request.Request(target, data=body, headers=fwd, method=method)
            with urllib.request.urlopen(req, context=SSL_CTX, timeout=30) as resp:
                rb = resp.read()
                self.send_response(resp.status)
                self.send_header('Content-Type', resp.headers.get('Content-Type', 'application/json'))
                self.cors(); self.end_headers()
                self.wfile.write(rb)
                print(f"  OK {resp.status} ({len(rb)} bytes)")
        except urllib.error.HTTPError as e:
            eb = e.read()
            print(f"  ERR {e.code}: {eb[:200]}")
            self.send_response(e.code)
            self.send_header('Content-Type', 'application/json')
            self.cors(); self.end_headers(); self.wfile.write(eb)
        except Exception as e:
            print(f"  ERR: {e}")
            self.send_response(500); self.cors(); self.end_headers()
            self.wfile.write(json.dumps({'error': str(e)}).encode())

    def cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Authorization, Content-Type, Accept')

if __name__ == '__main__':
    print("=" * 55)
    print("  EarthRanger Dashboard Proxy")
    print("=" * 55)
    print(f"\n  Servidor en:   http://localhost:{PORT}")
    print(f"  Dashboard en:  http://localhost:{PORT}/dashboard")
    print("\n  Presiona Ctrl+C para detener.\n")
    print("-" * 55)
    server = HTTPServer(('localhost', PORT), ProxyHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Servidor detenido.")
