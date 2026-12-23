#!/usr/bin/env python3
"""Static server that behaves like GitHub Pages for tests: gzip for text, cache-control max-age=600,
extensionless URLs (/about -> about.html), 404.html with status 404. Usage: serve.py ROOT PORT"""
import gzip, http.server, mimetypes, os, sys, socketserver, hashlib
ROOT = os.path.abspath(sys.argv[1]); PORT = int(sys.argv[2])
TEXT = (".html", ".css", ".js", ".json", ".xml", ".svg", ".txt", ".webmanifest", ".md")
mimetypes.add_type("application/manifest+json", ".webmanifest"); mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("image/webp", ".webp")
_CACHE = {}
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def do_HEAD(self): self.do_GET(head=True)
    def do_GET(self, head=False):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        rel = os.path.normpath(path.lstrip("/"))
        if rel in (".", ""): rel = "index.html"
        full = os.path.join(ROOT, rel)
        status = 200
        if not full.startswith(ROOT): full = None
        if full and os.path.isdir(full): full = os.path.join(full, "index.html")
        if full and not os.path.isfile(full) and os.path.isfile(full + ".html"): full += ".html"
        if not full or not os.path.isfile(full):
            full, status = os.path.join(ROOT, "404.html"), 404
        try:
            st = os.stat(full); key = (full, st.st_mtime_ns, st.st_size)
            ext = os.path.splitext(full)[1].lower()
            gz = ext in TEXT and "gzip" in self.headers.get("Accept-Encoding", "")
            ck = key + (gz,)
            if ck not in _CACHE:
                data = open(full, "rb").read()
                _CACHE[ck] = gzip.compress(data, 6) if gz else data
                if len(_CACHE) > 6000: _CACHE.clear()
            body = _CACHE[ck]
        except OSError:
            self.send_error(404); return
        ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
        if ext in (".html", ".css", ".js", ".json", ".xml", ".txt", ".md"): ctype += "; charset=utf-8"
        self.send_response(status)
        self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "max-age=600"); self.send_header("Vary", "Accept-Encoding")
        if gz: self.send_header("Content-Encoding", "gzip")
        self.end_headers()
        if not head: self.wfile.write(body)
class S(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True; allow_reuse_address = True; request_queue_size = 128
S(("127.0.0.1", PORT), H).serve_forever()
