#!/usr/bin/env python3
"""Static preview server for the Block Clips project.

Serves the repo root on 0.0.0.0:38333 so the Arena live preview can reach it.
  /                                   -> redirect to the preview app
  /preview/?project=...&scale=0.5     -> preview/index.html (engine playback)
  /blocky-shorts/...                  -> engine assets (three.js, fonts)
  /projects/lie-inch/...              -> story.json, build/timing.json, audio/vo.mp3

Supports HTTP Range requests so the voiceover can seek in the browser.
"""
import mimetypes
import os
import sys
import urllib.parse
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "38333"))

mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/javascript", ".mjs")
mimetypes.add_type("application/json", ".json")
mimetypes.add_type("font/otf", ".otf")
mimetypes.add_type("font/ttf", ".ttf")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("audio/mpeg", ".mp3")
mimetypes.add_type("text/markdown", ".md")
mimetypes.add_type("image/jpeg", ".jpg")


class Handler(BaseHTTPRequestHandler):
    server_version = "BlockClipsPreview/1.0"

    def log_message(self, fmt, *args):  # flush so the process log shows requests
        sys.stdout.write("[preview] %s\n" % (fmt % args))
        sys.stdout.flush()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)

        if path in ("/", ""):
            self.send_response(302)
            self.send_header(
                "Location", "/preview/?project=%2Fprojects%2Flie-inch%2F&scale=0.5&q=0.82"
            )
            self.end_headers()
            return

        rel = path.lstrip("/")
        if path.endswith("/"):
            rel += "index.html"
        target = os.path.realpath(os.path.join(ROOT, rel))
        if not (target == ROOT or target.startswith(ROOT + os.sep)) or not os.path.isfile(target):
            self.send_error(404, "Not found: " + path)
            return

        ctype, _ = mimetypes.guess_type(target)
        ctype = ctype or "application/octet-stream"
        size = os.path.getsize(target)
        range_hdr = self.headers.get("Range")

        start, end, status = 0, size - 1, 200
        if range_hdr and range_hdr.startswith("bytes=") and size:
            spec = range_hdr[6:].split(",")[0].strip()
            try:
                if spec.startswith("-"):
                    start = max(0, size - int(spec[1:]))
                else:
                    a, _, b = spec.partition("-")
                    start = int(a) if a else 0
                    end = int(b) if b else size - 1
                end = min(end, size - 1)
                if start <= end:
                    status = 206
                else:
                    start, end, status = 0, size - 1, 200
            except ValueError:
                start, end, status = 0, size - 1, 200

        length = end - start + 1
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Access-Control-Allow-Origin", "*")
        if target.endswith((".html", ".json", ".js", ".mjs", ".css")):
            self.send_header("Cache-Control", "no-store")
        if status == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()

        if self.command == "HEAD":
            return
        with open(target, "rb") as f:
            f.seek(start)
            remaining = length
            while remaining > 0:
                chunk = f.read(min(65536, remaining))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except BrokenPipeError:
                    break
                remaining -= len(chunk)

    do_HEAD = do_GET


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"[preview] serving {ROOT} on http://0.0.0.0:{PORT} (preview: /preview/)", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
