# I keep this app dependency free on purpose: Python's standard library
# is enough to serve a page and a health endpoint, so my image stays small.
import os
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = b"ok"
        else:
            body = f"Hello from my container. Hostname: {socket.gethostname()}".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(f"{self.address_string()} {format % args}", flush=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"I listen on port {port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()