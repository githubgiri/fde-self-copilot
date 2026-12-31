"""Shared plumbing for the two mock REST services (standard library only, read-only)."""
from __future__ import annotations

import csv
import json
import pathlib
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATA = pathlib.Path(__file__).resolve().parents[3] / "data"


def load_csv(rel):
    with open(DATA / rel, newline="") as f:
        return list(csv.DictReader(f))


def mask(value: str) -> str:
    return "****" + value[-4:] if value else value


class Router(BaseHTTPRequestHandler):
    """Subclasses set ROUTES = [(regex, method_name)]. GET only: these systems are read-only to SDC."""
    ROUTES: list = []
    server_version = "sdc-mock/1.0"

    def log_message(self, fmt, *args):  # keep test output clean; never log bodies (they hold SSI data)
        pass

    def _send(self, code, body):
        raw = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        path, _, query = self.path.partition("?")
        params = dict(p.split("=", 1) for p in query.split("&") if "=" in p)
        for pattern, name in self.ROUTES:
            m = re.fullmatch(pattern, path)
            if m:
                code, body = getattr(self, name)(*m.groups(), **params)
                return self._send(code, body)
        self._send(404, {"error": "not found"})

    def _read_only(self):
        self._send(405, {"error": "read-only service: writes are not allowed"})

    do_POST = do_PUT = do_PATCH = do_DELETE = _read_only


def serve(handler, port):
    httpd = ThreadingHTTPServer(("127.0.0.1", port), handler)
    print(f"{handler.__name__} on http://127.0.0.1:{port} (Ctrl+C to stop)")
    httpd.serve_forever()
