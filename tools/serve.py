#!/usr/bin/env python3
"""本機伺服器：只提供 site/ 靜態檔，關閉快取；api/ 與 ws 一律回 404（離線）。"""
import http.server, functools, pathlib, sys
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"

class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json",
                      ".wasm": "application/wasm", ".svg": "image/svg+xml"}
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def do_POST(self):
        self.send_error(404, "offline")
    do_PUT = do_DELETE = do_POST
    def log_message(self, fmt, *a):
        if " 404 " in (fmt % a) or "404" in str(a): sys.stderr.write("404 %s\n" % self.path)

print(f"Survivors RO mod: http://localhost:{PORT}")
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(H, directory=str(SITE))).serve_forever()
