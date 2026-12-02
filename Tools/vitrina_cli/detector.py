from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import List, Optional, Tuple

from .config import GENERATED_FILE, VitrinaConfig

APPLICATION = "com.apple.product-type.application"
UNIT_TEST = "com.apple.product-type.bundle.unit-test"
FALLBACK_SIMULATOR = "iPhone 17 Pro"

TARGET_BLOCK = re.compile(r"isa = PBXNativeTarget;(.*?)\n\t\t};", re.DOTALL)
TARGET_NAME = re.compile(r'^\s*name = "?(.+?)"?;$', re.MULTILINE)
PRODUCT_TYPE = re.compile(r'productType = "(.+?)";')


class VitrinaDetectionError(Exception):
    pass


def detect(root: Path) -> VitrinaConfig:
    """Lee el proyecto de Xcode que hay en `root` y arma la configuración de Vitrina."""
    root = root.resolve()
    project = _single(root, "*.xcodeproj", "proyecto .xcodeproj")
    app, tests = _targets(project)
    return VitrinaConfig(
        root=root,
        module=_module_name(app),
        sources=[root / app] if (root / app).is_dir() else [root],
        generated=root / tests / GENERATED_FILE,
        scheme=_scheme(project, app),
        test_target=tests,
        destination=f"platform=iOS Simulator,name={_simulator()}",
        project=project,
        workspace=_workspace(root),
    )


def _single(root: Path, pattern: str, description: str) -> Path:
    matches = sorted(root.glob(pattern))
    if not matches:
        raise VitrinaDetectionError(f"No encontré un {description} en {root}")
    if len(matches) > 1:
        names = ", ".join(match.name for match in matches)
        raise VitrinaDetectionError(f"Hay varios ({names}); corre Vitrina en la carpeta de uno solo")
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
