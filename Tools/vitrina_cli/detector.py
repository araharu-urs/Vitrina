from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple

APPLICATION = "com.apple.product-type.application"
UNIT_TEST = "com.apple.product-type.bundle.unit-test"
FALLBACK_SIMULATOR = "iPhone 17 Pro"

TARGET_BLOCK = re.compile(r"isa = PBXNativeTarget;(.*?)\n\t\t};", re.DOTALL)
TARGET_NAME = re.compile(r'^\s*name = "?(.+?)"?;$', re.MULTILINE)
PRODUCT_TYPE = re.compile(r'productType = "(.+?)";')


class VitrinaDetectionError(Exception):
    pass


def detect(root: Path) -> Dict[str, object]:
    """Deduce la configuración de Vitrina a partir del proyecto de Xcode que hay en `root`."""
    project = _single(root, "*.xcodeproj", "proyecto .xcodeproj")
    workspace = _workspace(root)
    app, tests = _targets(project)
    container = {"workspace": workspace.name} if workspace else {"project": project.name}
    return {
        "module": _module_name(app),
        "sources": [app] if (root / app).is_dir() else ["."],
        "generated": f"{tests}/VitrinaGenerated.swift",
        **container,
        "scheme": _scheme(project, app),
        "testTarget": tests,
        "destination": f"platform=iOS Simulator,name={_simulator()}",
        "output": ".vitrina",
        "port": 8787,
    }


def _single(root: Path, pattern: str, description: str) -> Path:
    matches = sorted(root.glob(pattern))
    if not matches:
        raise VitrinaDetectionError(f"No encontré un {description} en {root}")
    if len(matches) > 1:
        names = ", ".join(match.name for match in matches)
        raise VitrinaDetectionError(f"Hay varios ({names}); crea vitrina.json a mano o usa --config")
    return matches[0]


def _workspace(root: Path) -> Optional[Path]:
    workspaces = sorted(root.glob("*.xcworkspace"))
    return workspaces[0] if len(workspaces) == 1 else None


def _targets(project: Path) -> Tuple[str, str]:
    pbxproj = (project / "project.pbxproj").read_text(encoding="utf-8")
    targets: List[Tuple[str, str]] = []
    for block in TARGET_BLOCK.findall(pbxproj):
        name = TARGET_NAME.search(block)
        product = PRODUCT_TYPE.search(block)
        if name and product:
            targets.append((name.group(1), product.group(1)))
    apps = [name for name, product in targets if product == APPLICATION]
    tests = [name for name, product in targets if product == UNIT_TEST]
    if not apps:
        raise VitrinaDetectionError(f"{project.name} no tiene un target de app")
    if not tests:
        raise VitrinaDetectionError(f"{project.name} no tiene un target de Unit Tests; agrégalo con la app como Host Application")
    for test in tests:
        for app in apps:
            if test == f"{app}Tests":
                return app, test
    return apps[0], tests[0]


def _module_name(target: str) -> str:
    module = re.sub(r"\W", "_", target)
    return f"_{module}" if module[0].isdigit() else module


def _scheme(project: Path, app: str) -> str:
    shared = sorted((project / "xcshareddata" / "xcschemes").glob("*.xcscheme"))
    names = [scheme.stem for scheme in shared]
    if not names or app in names:
        return app
    return names[0]


def _simulator() -> str:
    try:
        output = subprocess.run(
            ["xcrun", "simctl", "list", "devices", "available", "--json"],
            capture_output=True, text=True, check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return FALLBACK_SIMULATOR
    devices = json.loads(output).get("devices", {})
    runtimes = sorted((runtime for runtime in devices if ".iOS-" in runtime), key=_runtime_version, reverse=True)
    for runtime in runtimes:
        for device in devices[runtime]:
            if device["name"].startswith("iPhone"):
                return device["name"]
    return FALLBACK_SIMULATOR


def _runtime_version(runtime: str) -> Tuple[int, ...]:
    return tuple(int(part) for part in re.findall(r"\d+", runtime.split(".iOS-")[-1]))
