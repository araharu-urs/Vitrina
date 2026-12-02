from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

DEFAULT_CONFIG_NAME = "vitrina.json"

TEMPLATE = {
    "module": "MiApp",
    "sources": ["MiApp"],
    "generated": "MiAppTests/VitrinaGenerated.swift",
    "project": "MiApp.xcodeproj",
    "scheme": "MiApp",
    "testTarget": "MiAppTests",
    "destination": "platform=iOS Simulator,name=iPhone 17 Pro",
    "output": ".vitrina",
    "port": 8787,
}


class VitrinaConfigError(Exception):
    pass


@dataclass(frozen=True)
class VitrinaConfig:
    root: Path
    module: str
    sources: List[Path]
    generated: Path
    scheme: str
    test_target: str
    destination: str
    output: Path
    port: int
    project: Optional[Path] = None
    workspace: Optional[Path] = None

    @property
    def capture_directory(self) -> Path:
        return self.output / "capture"

    @property
    def site_directory(self) -> Path:
        return self.output / "site"

    @property
    def derived_data_directory(self) -> Path:
        return self.output / "DerivedData"

    @classmethod
    def load(cls, path: Path) -> "VitrinaConfig":
        if not path.exists():
            raise VitrinaConfigError(f"No existe {path}. Crea uno con: vitrina.py init")
        raw = json.loads(path.read_text(encoding="utf-8"))
        root = path.resolve().parent
        missing = [key for key in ("module", "sources", "generated", "scheme", "testTarget") if key not in raw]
        if missing:
            raise VitrinaConfigError(f"Faltan claves en {path.name}: {', '.join(missing)}")
        if "project" not in raw and "workspace" not in raw:
            raise VitrinaConfigError(f"{path.name} necesita 'project' o 'workspace'")
        return cls(
            root=root,
            module=raw["module"],
            sources=[root / source for source in raw["sources"]],
            generated=root / raw["generated"],
            scheme=raw["scheme"],
            test_target=raw["testTarget"],
            destination=raw.get("destination", TEMPLATE["destination"]),
            output=root / raw.get("output", TEMPLATE["output"]),
            port=int(raw.get("port", TEMPLATE["port"])),
            project=root / raw["project"] if "project" in raw else None,
            workspace=root / raw["workspace"] if "workspace" in raw else None,
        )

    @staticmethod
    def write_template(path: Path) -> None:
        if path.exists():
            raise VitrinaConfigError(f"{path} ya existe")
        path.write_text(json.dumps(TEMPLATE, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
