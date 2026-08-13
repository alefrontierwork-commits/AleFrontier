import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from router import SecurityLevel, analyze_job


def analyze_request(payload, token):
    expected = os.environ.get("ROUTER_API_TOKEN")
    if not expected or token != f"Bearer {expected}":
        return 401, {"error": "UNAUTHORIZED"}

    if not isinstance(payload, dict) or not isinstance(payload.get("text"), str):
        return 400, {"error": "INVALID_REQUEST"}

    level = payload.get("security_level", SecurityLevel.PUBLIC.value)
    try:
        result = analyze_job(payload["text"], SecurityLevel(level))
    except ValueError:
        return 400, {"error": "INVALID_SECURITY_LEVEL"}

    return 200, result


class RouterHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/analyze":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
        except (ValueError, json.JSONDecodeError):
            status, result = 400, {"error": "INVALID_JSON"}
        else:
            status, result = analyze_request(payload, self.headers.get("Authorization", ""))

        body = json.dumps(result, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        return


def serve():
    host = os.environ.get("ROUTER_HOST", "127.0.0.1")
    port = int(os.environ.get("ROUTER_PORT", "8080"))
    print(f"AleFrontier Router listening on http://{host}:{port}/analyze")
    HTTPServer((host, port), RouterHandler).serve_forever()


if __name__ == "__main__":
    serve()
