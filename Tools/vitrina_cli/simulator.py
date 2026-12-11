from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from .config import SIMULATOR_MODEL, SIMULATOR_NAME


class VitrinaSimulatorError(Exception):
    pass


@dataclass(frozen=True)
class VitrinaSimulator:
    udid: str
    name: str
    runtime: str
    was_booted: bool

    @property
    def destination(self) -> str:
        return f"platform=iOS Simulator,id={self.udid}"


def prepare() -> VitrinaSimulator:
    """Crea la primera vez el iPhone de Vitrina y lo enciende sin abrir la app Simulator."""
    runtime = _newest_ios_runtime()
    device = _existing_device(runtime) or _create_device(runtime)
    was_booted = device["state"] == "Booted"
    if not was_booted:
        _simctl("bootstatus", device["udid"], "-b")
    return VitrinaSimulator(udid=device["udid"], name=device["name"], runtime=runtime["name"], was_booted=was_booted)


def release(simulator: VitrinaSimulator) -> None:
    if not simulator.was_booted:
        _simctl("shutdown", simulator.udid, check=False)


def _newest_ios_runtime() -> Dict[str, Any]:
    runtimes = [
        runtime for runtime in json.loads(_simctl("list", "runtimes", "--json"))["runtimes"]
        if runtime.get("isAvailable") and ".iOS-" in runtime["identifier"]
    ]
    if not runtimes:
        raise VitrinaSimulatorError("No hay simuladores de iOS. Instálalos en Xcode: Settings → Components.")
    return max(runtimes, key=_version)


def _existing_device(runtime: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    devices = json.loads(_simctl("list", "devices", "--json"))["devices"].get(runtime["identifier"], [])
    for device in devices:
        if device.get("isAvailable") and device["name"].startswith(f"{SIMULATOR_NAME} "):
            return device
    return None


def _create_device(runtime: Dict[str, Any]) -> Dict[str, Any]:
    iphones: List[Dict[str, Any]] = [
        device_type for device_type in runtime.get("supportedDeviceTypes", [])
        if device_type.get("productFamily") == "iPhone"
    ]
    if not iphones:
        raise VitrinaSimulatorError(f"{runtime['name']} no tiene modelos de iPhone disponibles.")
    model = next((device_type for device_type in iphones if device_type["name"] == SIMULATOR_MODEL), iphones[0])
    name = f"{SIMULATOR_NAME} {model['name']}"
    udid = _simctl("create", name, model["identifier"], runtime["identifier"]).strip()
    print(f"Creé el simulador {name} ({runtime['name']}) para las capturas de Vitrina")
    return {"udid": udid, "name": name, "state": "Shutdown"}


def _version(runtime: Dict[str, Any]) -> Tuple[int, ...]:
    return tuple(int(part) for part in re.findall(r"\d+", runtime.get("version", "0")))


def _simctl(*arguments: str, check: bool = True) -> str:
    try:
        result = subprocess.run(["xcrun", "simctl", *arguments], capture_output=True, text=True, check=check)
    except OSError as error:
        raise VitrinaSimulatorError(f"No pude ejecutar xcrun simctl: {error}") from error
    except subprocess.CalledProcessError as error:
        detail = (error.stderr or error.stdout or "").strip()
        raise VitrinaSimulatorError(f"xcrun simctl {arguments[0]} falló: {detail}") from error
    return result.stdout
