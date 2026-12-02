from __future__ import annotations

import subprocess
from typing import List

from .config import VitrinaConfig


class VitrinaRecordError(Exception):
    pass


def record(config: VitrinaConfig) -> None:
    command = _command(config)
    print("$ " + " ".join(command))
    if subprocess.run(command, cwd=config.root).returncode != 0:
        raise VitrinaRecordError("xcodebuild falló. Revisa la salida de arriba.")
    if not (config.capture_directory / "vitrina-manifest.json").exists():
        raise VitrinaRecordError(f"La captura no generó el manifiesto en {config.capture_directory}")


def _command(config: VitrinaConfig) -> List[str]:
    container = ["-workspace", str(config.workspace)] if config.workspace else ["-project", str(config.project)]
    return [
        "xcodebuild",
        "test",
        *container,
        "-scheme", config.scheme,
        "-destination", config.destination,
        "-derivedDataPath", str(config.derived_data_directory),
        "-parallel-testing-enabled", "NO",
        "-skipMacroValidation",
        f"-only-testing:{config.test_target}/VitrinaCapture",
        "-quiet",
    ]
