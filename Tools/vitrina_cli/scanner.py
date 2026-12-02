from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterator, List, Optional

from .config import VitrinaConfig
from .swift_source import SwiftSyntaxError, mask, matching_bracket, skip_whitespace

PREVIEW = re.compile(r"#Preview\b")
TAG = re.compile(r"\.vitrina\s*\(")
MACRO = re.compile(r"#Vitrina\s*\(")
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
    macros = _macro_arguments(source, masked)
    for match in PREVIEW.finditer(masked):
        line = masked.count("\n", 0, match.start()) + 1
        location = f"{path.name}:{line}"
        macro = macros.get(_previous_token(masked, match.start()))
        try:
            preview = _preview(path, source, masked, match.end(), line, macro)
        except SwiftSyntaxError as error:
            warnings.append(f"{location}: no se pudo leer el preview ({error})")
            continue
        if preview is None:
            continue
        if "@Previewable" in preview.body:
            warnings.append(f"{location}: '{preview.name}' usa @Previewable, aún no soportado; se omite")
            continue
        yield preview


def _macro_arguments(source: str, masked: str) -> Dict[int, str]:
    arguments = {}
    for match in MACRO.finditer(masked):
        close = matching_bracket(masked, match.end() - 1)
        arguments[close] = source[match.end():close]
    return arguments


def _previous_token(masked: str, index: int) -> int:
    index -= 1
    while index >= 0 and masked[index].isspace():
        index -= 1
    return index


def _preview(path: Path, source: str, masked: str, index: int, line: int, macro: Optional[str]):
    index = skip_whitespace(masked, index)
    arguments = ""
    if index < len(masked) and masked[index] == "(":
        close = matching_bracket(masked, index)
        arguments = source[index + 1:close]
        index = skip_whitespace(masked, close + 1)
    if index >= len(masked) or masked[index] != "{":
        raise SwiftSyntaxError("falta el cuerpo { }")
    close = matching_bracket(masked, index)
    metadata = macro if macro is not None else _modifier_arguments(source, masked, index, close)
    if metadata is None:
        return None
    name = NAME.match(arguments)
    return VitrinaPreview(
        name=name.group(1) if name else path.stem,
        file=path,
        line=line,
        metadata=" ".join(metadata.split()),
        body=textwrap.dedent(source[index + 1:close].strip("\n")).strip(),
    )


def _modifier_arguments(source: str, masked: str, body_open: int, body_close: int) -> Optional[str]:
    tag = TAG.search(masked, body_open + 1, body_close)
    if tag is None:
        return None
    tag_close = matching_bracket(masked, tag.end() - 1)
    return source[tag.end():tag_close]
