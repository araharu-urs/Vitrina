from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

OUTPUT_DIRECTORY = ".vitrina"
GENERATED_FILE = "VitrinaGenerated.swift"
LAUNCHER_FILE = "vitrina"
SIMULATOR_NAME = "Vitrina"
SIMULATOR_MODEL = "iPhone 17 Pro"
PORT = 8787


@dataclass(frozen=True)
class VitrinaConfig:
    root: Path
    module: str
    sources: List[Path]
    generated: Path
    scheme: str
    test_target: str
    project: Optional[Path] = None
    workspace: Optional[Path] = None
    port: int = PORT

    @property
    def output(self) -> Path:
        return self.root / OUTPUT_DIRECTORY

    @property
    def launcher(self) -> Path:
        return self.root / LAUNCHER_FILE

    @property
    def capture_directory(self) -> Path:
        return self.output / "capture"

    @property
    def site_directory(self) -> Path:
        return self.output / "site"

    @property
    def derived_data_directory(self) -> Path:
        return self.output / "DerivedData"
