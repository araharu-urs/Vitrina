from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from . import detector, generator, launcher, recorder, scanner, server, site
from .config import VitrinaConfig
from .detector import VitrinaDetectionError
from .recorder import VitrinaRecordError
from .server import VitrinaServerError
from .simulator import VitrinaSimulatorError
from .site import VitrinaSiteError
from .swift_source import SwiftSyntaxError


def main(argv: Optional[List[str]] = None) -> int:
    arguments = _parser().parse_args(argv)
    try:
        arguments.handler(arguments)
    except (
        VitrinaDetectionError,
        VitrinaRecordError,
        VitrinaServerError,
        VitrinaSimulatorError,
        VitrinaSiteError,
        SwiftSyntaxError,
    ) as error:
        print(f"vitrina: {error}", file=sys.stderr)
        return 1
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="vitrina.py", description="Web catalog of SwiftUI components.")
    parser.add_argument("--path", type=Path, default=Path("."), help="folder of the .xcodeproj (defaults to the current one)")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("scan", help="generates VitrinaGenerated.swift").set_defaults(handler=_scan)
    commands.add_parser("record", help="captures in the simulator").set_defaults(handler=_record)
    commands.add_parser("build", help="builds the static site").set_defaults(handler=_build)

    serve = commands.add_parser("serve", help="serves the site locally")
    serve.add_argument("--no-open", action="store_true", help="do not open the browser")
    serve.set_defaults(handler=_serve)

    run = commands.add_parser("run", help="scan + record + build + serve")
    run.add_argument("--no-open", action="store_true", help="do not open the browser")
    run.set_defaults(handler=_run)
    return parser


def _config(arguments: argparse.Namespace) -> VitrinaConfig:
    return detector.detect(arguments.path)


def _scan(arguments: argparse.Namespace) -> None:
    config = _config(arguments)
    result = scanner.scan(config)
    for warning in result.warnings:
        print(f"warning: {warning}", file=sys.stderr)
    generator.write(config, result)
    counts = f"{len(result.previews)} previews ({result.unclassified} unclassified, {result.skipped} skipped)"
    print(f"{config.project.name} · tests: {config.test_target} · {counts} → {config.generated.relative_to(config.root)}")
    if launcher.write(config) is None:
        print(f"warning: a folder named {config.launcher.name} already exists; the ./vitrina script was not created", file=sys.stderr)


def _record(arguments: argparse.Namespace) -> None:
    recorder.record(_config(arguments))


def _build(arguments: argparse.Namespace) -> None:
    path = site.build(_config(arguments))
    print(f"Site ready at {path}")


def _serve(arguments: argparse.Namespace) -> None:
    server.serve(_config(arguments), open_browser=not arguments.no_open)


def _run(arguments: argparse.Namespace) -> None:
    _scan(arguments)
    _record(arguments)
    _build(arguments)
    _serve(arguments)
