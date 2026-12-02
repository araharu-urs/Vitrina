from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from . import detector, generator, recorder, scanner, server, site
from .config import DEFAULT_CONFIG_NAME, VitrinaConfig, VitrinaConfigError
from .detector import VitrinaDetectionError
from .recorder import VitrinaRecordError
from .site import VitrinaSiteError
from .swift_source import SwiftSyntaxError


def main(argv: Optional[List[str]] = None) -> int:
    arguments = _parser().parse_args(argv)
    try:
        arguments.handler(arguments)
    except (VitrinaConfigError, VitrinaDetectionError, VitrinaRecordError, VitrinaSiteError, SwiftSyntaxError) as error:
        print(f"vitrina: {error}", file=sys.stderr)
        return 1
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="vitrina.py", description="Catálogo web de componentes SwiftUI.")
    parser.add_argument("--config", type=Path, default=Path(DEFAULT_CONFIG_NAME), help="ruta a vitrina.json")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("init", help="detecta el proyecto y crea vitrina.json").set_defaults(handler=_init)
    commands.add_parser("scan", help="genera VitrinaGenerated.swift").set_defaults(handler=_scan)
    commands.add_parser("record", help="captura en el simulador").set_defaults(handler=_record)
    commands.add_parser("build", help="arma el sitio estático").set_defaults(handler=_build)

    serve = commands.add_parser("serve", help="sirve el sitio en local")
    serve.add_argument("--no-open", action="store_true", help="no abrir el navegador")
    serve.set_defaults(handler=_serve)

    run = commands.add_parser("run", help="scan + record + build + serve")
    run.add_argument("--no-open", action="store_true", help="no abrir el navegador")
    run.set_defaults(handler=_run)
    return parser


def _init(arguments: argparse.Namespace) -> None:
    if arguments.config.exists():
        raise VitrinaConfigError(f"{arguments.config} ya existe")
    _create_config(arguments.config)


def _load(arguments: argparse.Namespace) -> VitrinaConfig:
    if not arguments.config.exists():
        _create_config(arguments.config)
    return VitrinaConfig.load(arguments.config)


def _create_config(path: Path) -> None:
    values = detector.detect(path.resolve().parent)
    VitrinaConfig.write(path, values)
    print(f"Creé {path} a partir del proyecto:")
    for key in ("project", "workspace", "module", "scheme", "testTarget", "destination"):
        if key in values:
            print(f"  {key}: {values[key]}")


def _scan(arguments: argparse.Namespace) -> None:
    config = _load(arguments)
    result = scanner.scan(config)
    for warning in result.warnings:
        print(f"aviso: {warning}", file=sys.stderr)
    generator.write(config, result)
    print(f"{len(result.previews)} previews → {config.generated.relative_to(config.root)}")


def _record(arguments: argparse.Namespace) -> None:
    recorder.record(_load(arguments))


def _build(arguments: argparse.Namespace) -> None:
    path = site.build(_load(arguments))
    print(f"Sitio listo en {path}")


def _serve(arguments: argparse.Namespace) -> None:
    server.serve(_load(arguments), open_browser=not arguments.no_open)


def _run(arguments: argparse.Namespace) -> None:
    _scan(arguments)
    _record(arguments)
    _build(arguments)
    _serve(arguments)
