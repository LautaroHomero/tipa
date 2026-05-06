from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse


class DemoAPIHandler(BaseHTTPRequestHandler):
    server_version = "tipa-demo/0.1"

    def _send_json(self, status: int, payload: object) -> None:
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_json_body(self) -> object | None:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return None
        raw = self.rfile.read(length)
        if not raw:
            return None
        return json.loads(raw.decode("utf-8"))

    def log_message(self, fmt: str, *args) -> None:
        # Keep logs readable when running locally
        super().log_message(fmt, *args)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path

        if path == "/health":
            return self._send_json(200, {"status": "ok"})

        if path == "/users":
            users = self.server.users  # type: ignore[attr-defined]
            return self._send_json(200, users)

        return self._send_json(404, {"error": "not_found"})

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path

        if path != "/users":
            return self._send_json(404, {"error": "not_found"})

        try:
            body = self._read_json_body()
        except json.JSONDecodeError:
            return self._send_json(400, {"error": "invalid_json"})

        if not isinstance(body, dict):
            return self._send_json(400, {"error": "invalid_body"})

        name = body.get("name")
        if name is not None and not isinstance(name, str):
            return self._send_json(422, {"error": "name_must_be_string"})

        users = self.server.users  # type: ignore[attr-defined]
        next_id = self.server.next_id  # type: ignore[attr-defined]
        user = {"id": next_id, "name": name or f"user-{next_id}"}
        users.append(user)
        self.server.next_id = next_id + 1  # type: ignore[attr-defined]
        return self._send_json(201, user)


def main() -> None:
    parser = argparse.ArgumentParser(description="Tiny demo API for tipa")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    httpd: ThreadingHTTPServer = ThreadingHTTPServer((args.host, args.port), DemoAPIHandler)
    httpd.users = []  # type: ignore[attr-defined]
    httpd.next_id = 1  # type: ignore[attr-defined]

    print(f"Demo API listening on http://{args.host}:{args.port}")
    print("Endpoints: GET /health, GET /users, POST /users")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()

