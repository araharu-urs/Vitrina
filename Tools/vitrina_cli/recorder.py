from __future__ import annotations

import subprocess
from typing import List

from . import simulator
from .config import VitrinaConfig


class VitrinaRecordError(Exception):
    pass


def record(config: VitrinaConfig) -> None:
    device = simulator.prepare()
    print(f"Capturing on {device.name} · {device.runtime}, without opening the Simulator app")
    try:
        command = _command(config, device.destination)
        print("$ " + " ".join(command))
        if subprocess.run(command, cwd=config.root).returncode != 0:
            raise VitrinaRecordError("xcodebuild failed. Check the output above.")
    finally:
        simulator.release(device)
    if not (config.capture_directory / "vitrina-manifest.json").exists():
        raise VitrinaRecordError(f"The capture did not produce a manifest in {config.capture_directory}")


def _command(config: VitrinaConfig, destination: str) -> List[str]:
    container = ["-workspace", str(config.workspace)] if config.workspace else ["-project", str(config.project)]
    return [
        "xcodebuild",
        "test",
        *container,
        "-scheme", config.scheme,
        "-destination", destination,
        "-derivedDataPath", str(config.derived_data_directory),
        "-parallel-testing-enabled", "NO",
        f"-only-testing:{config.test_target}/VitrinaCapture",
        "-quiet",
    ]
