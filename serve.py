#!/usr/bin/env python3
"""Local preview server.

Mirrors the one nginx rule that matters for previewing: `try_files $uri $uri.html`,
so /privacy, /terms and /support resolve the same way they do in production
instead of 404-ing the way a plain `python3 -m http.server` would.

    python3 serve.py [port]        # default 8765
"""

import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))


class TryFilesHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        local = super().translate_path(path)
        if not os.path.exists(local) and os.path.isfile(local + ".html"):
            return local + ".html"
        return local

    def end_headers(self):
        # Preview only: never let a stale asset hide an edit.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    handler = partial(TryFilesHandler, directory=ROOT)
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print("TrackMyGeld preview → http://localhost:%d" % port, flush=True)
        httpd.serve_forever()


if __name__ == "__main__":
    main()
