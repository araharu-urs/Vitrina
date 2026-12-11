from __future__ import annotations

import errno
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from .config import VitrinaConfig


class VitrinaServerError(Exception):
    pass


class _VitrinaRequestHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def serve(config: VitrinaConfig, open_browser: bool) -> None:
    handler = partial(_VitrinaRequestHandler, directory=str(config.site_directory))
    try:
        server = ThreadingHTTPServer(("127.0.0.1", config.port), handler)
    except OSError as error:
        if error.errno != errno.EADDRINUSE:
            raise
        raise VitrinaServerError(
            f"Port {config.port} is busy; another catalog is probably open. "
            "Go to that terminal, press Ctrl+C and run ./vitrina run again"
        ) from error
    url = f"http://127.0.0.1:{config.port}"
    print(f"Vitrina at {url} (Ctrl+C to stop)")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
    finally:
        server.server_close()
