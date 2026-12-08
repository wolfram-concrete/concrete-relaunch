import http.server, os, socketserver, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
PORT = int(os.environ.get("PORT") or 4455)


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path)
        # Wie Vercel mit cleanUrls: die Datei schlaegt den gleichnamigen Ordner,
        # damit /markenkommunikation-der-zukunft nicht in das Verzeichnis umgeleitet wird.
        if not path.endswith("/") and os.path.isfile(p + ".html"):
            return p + ".html"
        return p

    def log_message(self, fmt, *args):
        sys.stderr.write("%s\n" % (fmt % args))


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


os.chdir(ROOT)
with Server(("127.0.0.1", PORT), Handler) as httpd:
    print("serving %s on http://localhost:%d" % (ROOT, PORT), flush=True)
    httpd.serve_forever()
