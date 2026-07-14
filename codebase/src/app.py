#!/usr/bin/env python3
"""Tiny one-file HTTP app for the onboarding capstone environment.

Stdlib only, no dependencies. Serves a single root endpoint.
"""

import http.server

PORT = 8080


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/":
            self._respond(200, "Tiny web app is running.\n")
        else:
            self._respond(404, "Not found.\n")

    def _respond(self, status: int, body: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body.encode())

    def log_message(self, format_str: str, *args: object) -> None:
        pass


if __name__ == "__main__":
    # HTTPServer sets allow_reuse_address, so restarts don't hit
    # "Address already in use" while the old socket drains TIME_WAIT.
    with http.server.HTTPServer(("0.0.0.0", PORT), Handler) as httpd:
        httpd.serve_forever()
