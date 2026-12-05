"""Minimal authenticated HTTP API for one-person Raspberry Pi 3 demo."""
import hmac
import json
import logging
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from .cloud import ask
from .config import token

MAX_BODY = 8192


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, payload):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def authorized(self):
        return hmac.compare_digest(
            self.headers.get("Authorization", ""),
            "Bearer " + self.server.access_token,
        )

    def do_GET(self):
        if self.path == "/health":
            return self.respond(200, {"status": "ok", "inference": "cloud"})
        return self.respond(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/v1/chat":
            return self.respond(404, {"error": "Not found"})
        if not self.authorized():
            return self.respond(401, {"error": "Unauthorized"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_BODY:
                return self.respond(413, {"error": "Invalid request size"})
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict):
                raise ValueError("Expected JSON object")
            return self.respond(200, ask(payload["question"]))
        except (ValueError, KeyError) as exc:
            return self.respond(400, {"error": str(exc)})
        except RuntimeError:
            # Provider exceptions may carry sensitive details; never log their body.
            logging.warning("Cloud inference failed")
            return self.respond(502, {"error": "Cloud inference unavailable"})


def main():
    host = os.environ.get("RESEARCH_BIND", "127.0.0.1")
    port = int(os.environ.get("RESEARCH_PORT", "8765"))
    server = HTTPServer((host, port), Handler)
    server.access_token = token()
    logging.basicConfig(level=logging.INFO)
    print(f"Q&A API listening on {host}:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
