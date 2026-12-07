"""GET /jobs?city=Pune&q=analyst  ->  JSON list, newest first.
Optional: fresher=false to include non-fresher posts. Stdlib only.
Run: python server.py   (PORT env var, default 8000)"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs

from jobfeed.feed import load, search

JOBS = load()  # 325 rows: load once at startup

class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/health":
            return self._send(200, {"ok": True})
        if url.path.rstrip("/") != "/jobs":
            return self._send(404, {"error": "not found, try /jobs?city=Pune&q=analyst"})
        qs = parse_qs(url.query)
        first = lambda k: qs.get(k, [None])[0]
        fresher = (first("fresher") or "true").lower() not in ("false", "0", "no")
        self._send(200, search(JOBS, city=first("city"), role_contains=first("q"), fresher_only=fresher))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"listening on :{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
