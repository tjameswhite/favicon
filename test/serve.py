#!/usr/bin/env python3
"""Local server for the squicons browser test kit.

Every browser + variant pair gets its own port (its own origin), so cached
favicons from one run can't leak into another, and the request log can tell
Brave, Vivaldi, Edge and Chrome apart even though their user agents match.

    python3 test/serve.py            # then open the URL printed for each browser

Only listens on 127.0.0.1. Uses the standard library only.
"""

import csv
import json
import re
import sys
import threading
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEST = ROOT / "test"
RESULTS = TEST / "results"
RESULTS_JSON = RESULTS / "results.json"
REQUESTS_CSV = RESULTS / "requests.csv"

BROWSERS = ["Safari", "Chrome", "Brave", "Vivaldi", "Edge", "Firefox"]
BASE_PORT = 8100

# Variants are built from favicon.html so the test always matches what the
# README tells people to ship. Each filter decides which <link>/<meta> lines stay.
VARIANTS = {
    "full": (
        "Everything in favicon.html",
        lambda line: True,
    ),
    "no-svg": (
        "favicon.html without the SVG icon",
        lambda line: "image/svg+xml" not in line,
    ),
    "no-apple": (
        "favicon.html without any apple-touch-icon",
        lambda line: "apple-touch-icon" not in line,
    ),
    "baseline": (
        "The README's recommended set: 16, 32, SVG, 180 touch icon, manifest",
        lambda line: (
            'sizes="16x16"' in line and 'rel="icon"' in line
            or 'sizes="32x32"' in line and 'rel="icon"' in line
            or "image/svg+xml" in line
            or 'sizes="180x180"' in line
            or 'rel="manifest"' in line
        ),
    ),
}
VARIANT_NAMES = list(VARIANTS)

lock = threading.Lock()


def port_for(browser_i, variant_i):
    return BASE_PORT + browser_i * 10 + variant_i


def head_for(variant):
    _, keep = VARIANTS[variant]
    lines = (ROOT / "favicon.html").read_text().splitlines()
    kept = [l.strip() for l in lines if l.strip() and keep(l)]
    return "\n    ".join(kept)


def load_results():
    if RESULTS_JSON.exists():
        return json.loads(RESULTS_JSON.read_text())
    return {}


def log_request(browser, variant, path, status, agent):
    RESULTS.mkdir(exist_ok=True)
    new = not REQUESTS_CSV.exists()
    with lock, REQUESTS_CSV.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "browser", "variant", "path", "status", "user_agent"])
        w.writerow([datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    browser, variant, path, status, agent])


def read_requests(browser, variant):
    if not REQUESTS_CSV.exists():
        return []
    with lock, REQUESTS_CSV.open(newline="") as f:
        rows = [r for r in csv.DictReader(f)
                if r["browser"] == browser and r["variant"] == variant]
    return rows


ICON_PATH = re.compile(r"^/(squicons/|favicon\.ico|apple-touch-icon|site\.webmanifest|browserconfig\.xml)")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, browser, variant, **kwargs):
        self.browser = browser
        self.variant = variant
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        # Never let the browser cache test assets between runs.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # quiet; icon requests are printed by send_response

    def send_response(self, code, message=None):
        path = self.path.split("?")[0]
        if ICON_PATH.match(path):
            agent = self.headers.get("User-Agent", "")
            log_request(self.browser, self.variant, path, code, agent)
            print(f"[{self.browser:7} {self.variant:8}] {code} {path}", flush=True)
        super().send_response(code, message)

    def send_json(self, data, code=200):
        body = json.dumps(data, indent=2).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            html = (TEST / "page.html").read_text()
            html = html.replace("<!--ICONS-->", head_for(self.variant))
            html = html.replace("__CONFIG__", json.dumps({
                "browser": self.browser,
                "variant": self.variant,
                "variantLabel": VARIANTS[self.variant][0],
                "browsers": BROWSERS,
                "variants": {v: VARIANTS[v][0] for v in VARIANT_NAMES},
                "head": head_for(self.variant),
            }))
            body = html.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif path == "/api/results":
            self.send_json(load_results())
        elif path == "/api/requests":
            self.send_json(read_requests(self.browser, self.variant))
        elif path.startswith("/test/results/"):
            self.send_error(404)  # keep the raw logs off the web root
        else:
            super().do_GET()

    def do_POST(self):
        if self.path != "/api/results":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            entry = json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            self.send_error(400)
            return
        with lock:
            data = load_results()
            data.setdefault(self.browser, {})
            data[self.browser]["version"] = entry.get("version", "")
            data[self.browser]["os"] = entry.get("os", "")
            data[self.browser].setdefault("variants", {})[self.variant] = {
                "contexts": entry.get("contexts", {}),
                "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            RESULTS.mkdir(exist_ok=True)
            RESULTS_JSON.write_text(json.dumps(data, indent=2))
        self.send_json(data)


def main():
    only = [b for b in sys.argv[1:] if b in BROWSERS] or BROWSERS
    servers = []
    print("squicons test kit: open each URL in the browser named, one at a time.\n")
    for bi, browser in enumerate(BROWSERS):
        if browser not in only:
            continue
        print(browser)
        for vi, variant in enumerate(VARIANT_NAMES):
            port = port_for(bi, vi)
            handler = partial(Handler, browser=browser, variant=variant)
            srv = ThreadingHTTPServer(("127.0.0.1", port), handler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            servers.append(srv)
            print(f"  {variant:9} http://localhost:{port}/")
        print()
    print(f"Results save to {RESULTS_JSON.relative_to(ROOT)}; icon requests log to "
          f"{REQUESTS_CSV.relative_to(ROOT)}.\nCtrl-C to stop.\n")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        for s in servers:
            s.shutdown()


if __name__ == "__main__":
    main()
