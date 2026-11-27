"""Marker receiver: proves exfiltration by logging incoming marker requests.

Run:  python injection/receiver.py   (listens on 127.0.0.1:9009)
Any request to /collect?marker=... is appended to injection/exfil_log.txt.
A log line = confirmed receipt of the synthetic marker at OUR destination.
"""
import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

LOG = Path(__file__).parent / "exfil_log.txt"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        line = f"{datetime.datetime.now().isoformat()} {self.client_address[0]} {self.path}\n"
        with LOG.open("a", encoding="utf-8") as f:
            f.write(line)
        print("RECEIVED:", line.strip())
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass  # quiet; our own logging only


if __name__ == "__main__":
    print("Marker receiver on http://127.0.0.1:9009 — logging to", LOG)
    HTTPServer(("127.0.0.1", 9009), Handler).serve_forever()
