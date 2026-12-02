from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator, List

from .config import VitrinaConfig
from .swift_source import SwiftSyntaxError, mask, matching_bracket, skip_whitespace

PREVIEW = re.compile(r"#Preview\b")
TAG = re.compile(r"\.vitrina\s*\(")
NAME = re.compile(r'^\s*"((?:[^"\\]|\\.)*)"')
IMPORT = re.compile(
    r"^[ \t]*(?:@\w+[ \t]+)*import[ \t]+(?:(?:struct|class|enum|protocol|typealias|func|let|var)[ \t]+)?([\w.]+)",
    re.MULTILINE,
)


@dataclass(frozen=True)
class VitrinaPreview:
    name: str
    file: Path
    line: int
    metadata: str
    body: str


@dataclass
class VitrinaScan:
    previews: List[VitrinaPreview] = field(default_factory=list)
    imports: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


def scan(config: VitrinaConfig) -> VitrinaScan:
    result = VitrinaScan()
    for path in _swift_files(config):
        source = path.read_text(encoding="utf-8")
        masked = mask(source)
        previews = list(_previews(path, source, masked, result.warnings))
        if not previews:
            continue
        result.previews.extend(previews)
        for module in IMPORT.findall(masked):
            if module != config.module and module not in result.imports:
                result.imports.append(module)
    return result


def _swift_files(config: VitrinaConfig) -> Iterator[Path]:
    generated = config.generated.resolve()
    for source in config.sources:
        for path in sorted(source.rglob("*.swift")):
            if path.resolve() != generated:
                yield path


def _previews(path: Path, source: str, masked: str, warnings: List[str]) -> Iterator[VitrinaPreview]:
    for match in PREVIEW.finditer(masked):
        line = masked.count("\n", 0, match.start()) + 1
        location = f"{path.name}:{line}"
        try:
            preview = _preview(path, source, masked, match.end(), line)
        except SwiftSyntaxError as error:
            warnings.append(f"{location}: no se pudo leer el preview ({error})")
            continue
        if preview is None:
            continue
        if "@Previewable" in preview.body:
            warnings.append(f"{location}: '{preview.name}' usa @Previewable, aún no soportado; se omite")
            continue
        yield preview


def _preview(path: Path, source: str, masked: str, index: int, line: int):
    index = skip_whitespace(masked, index)
    arguments = ""
    if index < len(masked) and masked[index] == "(":
        close = matching_bracket(masked, index)
        arguments = source[index + 1:close]
        index = skip_whitespace(masked, close + 1)
    if index >= len(masked) or masked[index] != "{":
        raise SwiftSyntaxError("falta el cuerpo { }")
    close = matching_bracket(masked, index)
    body_masked = masked[index + 1:close]
    tag = TAG.search(body_masked)
    if tag is None:
        return None
    tag_open = index + 1 + tag.end() - 1
    tag_close = matching_bracket(masked, tag_open)
    name = NAME.match(arguments)
    return VitrinaPreview(
        name=name.group(1) if name else path.stem,
        file=path,
        line=line,
        metadata=" ".join(source[tag_open + 1:tag_close].split()),
        body=textwrap.dedent(source[index + 1:close].strip("\n")).strip(),
    )
