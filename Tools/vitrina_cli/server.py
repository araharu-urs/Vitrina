from __future__ import annotations

import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from .config import VitrinaConfig


class _VitrinaRequestHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def serve(config: VitrinaConfig, open_browser: bool) -> None:
    handler = partial(_VitrinaRequestHandler, directory=str(config.site_directory))
    server = ThreadingHTTPServer(("127.0.0.1", config.port), handler)
    url = f"http://127.0.0.1:{config.port}"
    print(f"Vitrina en {url} (Ctrl+C para detener)")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
    finally:
        server.server_close()
