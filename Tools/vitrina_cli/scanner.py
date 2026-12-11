from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator, List, Optional, Set

from .config import VitrinaConfig
from .private_symbols import private_symbols
from .swift_source import SwiftSyntaxError, mask, matching_bracket, skip_whitespace

PREVIEW = re.compile(r"#Preview\b")
TAG = re.compile(r"\.vitrina\s*\(")
MARKER = re.compile(r"^\s*//+\s*#Vitrina\s*\((.*)\)\s*$")
UNCLASSIFIED = "category: .unclassified"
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
    classified: bool


@dataclass
class VitrinaScan:
    previews: List[VitrinaPreview] = field(default_factory=list)
    imports: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    skipped: int = 0

    @property
    def unclassified(self) -> int:
        return sum(1 for preview in self.previews if not preview.classified)


def scan(config: VitrinaConfig) -> VitrinaScan:
    result = VitrinaScan()
    for path in _swift_files(config):
        source = path.read_text(encoding="utf-8")
        masked = mask(source)
        previews = list(_previews(path, source, masked, result))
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


def _previews(path: Path, source: str, masked: str, result: VitrinaScan) -> Iterator[VitrinaPreview]:
    lines = source.splitlines()
    symbols = private_symbols(masked)
    for match in PREVIEW.finditer(masked):
        line = masked.count("\n", 0, match.start()) + 1
        location = f"{path.name}:{line}"
        marker = _marker_arguments(lines, line)
        try:
            preview = _preview(path, source, masked, match.end(), line, marker)
        except SwiftSyntaxError as error:
            result.warnings.append(f"{location}: no se pudo leer el preview ({error})")
            result.skipped += 1
            continue
        reason = _skip_reason(preview, symbols)
        if reason:
            result.warnings.append(f"{location}: '{preview.name}' {reason}; se omite")
            result.skipped += 1
            continue
        yield preview


def _skip_reason(preview: VitrinaPreview, symbols: Set[str]) -> Optional[str]:
    if "@Previewable" in preview.body:
        return "usa @Previewable, aún no soportado"
    body = mask(preview.body)
    used = sorted(symbol for symbol in symbols if re.search(rf"\b{re.escape(symbol)}\b", body))
    if used:
        return f"usa {', '.join(used)}, que es private en su archivo (cámbialo a internal para verlo en Vitrina)"
    return None


def _marker_arguments(lines: List[str], preview_line: int) -> Optional[str]:
    for text in reversed(lines[:preview_line - 1]):
        stripped = text.strip()
        if stripped and not stripped.startswith("//"):
            return None
        marker = MARKER.match(text)
        if marker:
            return marker.group(1)
    return None


def _preview(path: Path, source: str, masked: str, index: int, line: int, marker: Optional[str]):
    index = skip_whitespace(masked, index)
    arguments = ""
    if index < len(masked) and masked[index] == "(":
        close = matching_bracket(masked, index)
        arguments = source[index + 1:close]
        index = skip_whitespace(masked, close + 1)
    if index >= len(masked) or masked[index] != "{":
        raise SwiftSyntaxError("falta el cuerpo { }")
    close = matching_bracket(masked, index)
    metadata = marker if marker is not None else _modifier_arguments(source, masked, index, close)
    classified = metadata is not None
    name = NAME.match(arguments)
    return VitrinaPreview(
        name=name.group(1) if name else path.stem,
        file=path,
        line=line,
        metadata=" ".join(metadata.split()) if classified else UNCLASSIFIED,
        body=textwrap.dedent(source[index + 1:close].strip("\n")).strip(),
        classified=classified,
    )


def _modifier_arguments(source: str, masked: str, body_open: int, body_close: int) -> Optional[str]:
    tag = TAG.search(masked, body_open + 1, body_close)
    if tag is None:
        return None
    tag_close = matching_bracket(masked, tag.end() - 1)
    return source[tag.end():tag_close]
