"""Local server for web/ that behaves like the Vercel deployment: /<page> serves web/<page>.html when it exists
(/how-it-works), other /<canyon> and /<canyon>/<wall-id> paths (and old /<wall-id> ones) serve index.html (see web/vercel.json), and nothing is cached, so rebuilt wall data shows up on a plain reload.
usage: python3 scripts/serve.py [port=8000]   (from the repo root)"""
import functools, http.server, os, re, sys

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "web")
SLUG = re.compile(r"^/[a-z0-9-]+(/[a-z0-9-]+)?/?$")   # same rule as the rewrites in web/vercel.json: one or two words


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/version.json" and not os.path.exists(os.path.join(WEB, "version.json")):
            body = b'{"v":"local"}'                   # scripts/deploy.sh writes the real one; this avoids a 404 locally
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if path.startswith("/_vercel/"):              # Vercel Web Analytics script: exists only on Vercel, stub it so the console stays clean
            self.send_response(200)
            self.send_header("Content-Type", "application/javascript")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if SLUG.match(path) and os.path.exists(os.path.join(WEB, path.strip("/") + ".html")):
            self.path = path.rstrip("/") + ".html"
        elif SLUG.match(path) and not os.path.exists(os.path.join(WEB, path.strip("/"))):
            self.path = "/index.html"
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
http.server.ThreadingHTTPServer(("", port), functools.partial(Handler, directory=WEB)).serve_forever()
