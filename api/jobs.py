"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> {"count": n, "jobs": [...]}. Vercel-style handler."""
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from jobfeed.feed import load, search

JOBS = load(os.path.join(ROOT, "data", "jobs.json"))


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path.rstrip("/") not in ("/jobs", "/api/jobs"):
            return self._send(404, {"error": "not found"})
        q = parse_qs(u.query)
        one = lambda k: q.get(k, [None])[0]
        fresher = (one("fresher_only") or "true").lower() != "false"
        jobs = search(JOBS, city=one("city"), role_contains=one("q"), fresher_only=fresher)
        self._send(200, {"count": len(jobs), "jobs": jobs})

    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("", 8000), handler).serve_forever()
