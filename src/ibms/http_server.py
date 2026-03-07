from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any

from ibms.module_registry import load_registry


def build_health_payload() -> dict[str, Any]:
    modules = load_registry()
    return {
        "status": "ok",
        "service": "ibms",
        "registered_modules": [m.name for m in modules],
        "module_count": len(modules),
    }


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            payload = build_health_payload()
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        self.send_response(404)
        self.end_headers()


def run(host: str = "0.0.0.0", port: int = 8080) -> None:
    server = HTTPServer((host, port), RequestHandler)
    server.serve_forever()


if __name__ == "__main__":
    run()
