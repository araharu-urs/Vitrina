from __future__ import annotations

import shutil
from pathlib import Path

from .config import VitrinaConfig

WEB = Path(__file__).resolve().parent / "web"
MANIFEST = "vitrina-manifest.json"


class VitrinaSiteError(Exception):
    pass


def build(config: VitrinaConfig) -> Path:
    capture = config.capture_directory
    if not (capture / MANIFEST).exists():
        raise VitrinaSiteError(f"No hay captura en {capture}. Ejecuta primero: vitrina.py record")
    site = config.site_directory
    if site.exists():
        shutil.rmtree(site)
    shutil.copytree(WEB, site)
    shutil.copy2(capture / MANIFEST, site / MANIFEST)
    shutil.copytree(capture / "images", site / "images")
    return site
