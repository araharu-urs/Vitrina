from __future__ import annotations

import shutil
from pathlib import Path
from typing import Optional

from .config import VitrinaConfig

SOURCE = Path(__file__).resolve().parent / "vitrina.sh"


def write(config: VitrinaConfig) -> Optional[Path]:
    """Copia el script `vitrina` a la raíz del proyecto para correr `./vitrina run`."""
    target = config.launcher
    if target.is_dir():
        return None
    shutil.copyfile(SOURCE, target)
    target.chmod(0o755)
    return target
