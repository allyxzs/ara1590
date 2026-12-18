"""CLI + local server for ARA 1590 (127.0.0.1 only)."""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import PORT, DEMO, PAGE, analyze, demo_text, grafico_svg

class Handler(BaseHTTPRequestHandler):
    def _send(self, body, ctype):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/api/health":
            self._send(json.dumps({"ok": True, "agente": "ara1590", "porta": PORT}), "application/json")
        elif self.path == "/api/demo":
            self._send(json.dumps(analyze(DEMO)), "application/json")
        else:
            self._send(PAGE, "text/html; charset=utf-8")
    def do_POST(self):
        if self.path != "/api/assess":
            self.send_response(404); self.end_headers(); return
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        self._send(json.dumps(analyze(data)), "application/json")
    def log_message(self, *args):
        pass

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1590 1.0.0")
    elif cmd == "demo":
        print(demo_text())
    elif cmd == "assess":
        if len(args) < 2:
            print("usage: ara1590 assess <file.json>", file=sys.stderr); return 2
        with open(args[1], encoding="utf-8") as f:
            print(json.dumps(analyze(json.load(f)), indent=2, ensure_ascii=False))
    elif cmd == "grafico":
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as f: f.write(grafico_svg())
        else:
            sys.stdout.write(grafico_svg())
    elif cmd == "serve":
        print(f"ARA 1590 at http://127.0.0.1:{PORT}")
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    else:
        print(f"unknown command {cmd}", file=sys.stderr); return 2
    return 0
