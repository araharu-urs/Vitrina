from __future__ import annotations

import re
from typing import List, Set

from .swift_source import SwiftSyntaxError, matching_bracket

MODIFIERS = r"(?:\s+(?:static|class|final|lazy|nonisolated|mutating|@\w+))*"
KINDS = r"(?:struct|class|enum|actor|protocol|typealias|let|var|func)"
DECLARATION = re.compile(rf"\b(private|fileprivate){MODIFIERS}\s+{KINDS}\s+`?(\w+)")
EXTENSION = re.compile(r"\b(?:private|fileprivate)\s+extension\b[^{]*\{")
MEMBER = re.compile(rf"\b(?:static\s+|class\s+)?{KINDS}\s+`?(\w+)")


def private_symbols(masked: str) -> Set[str]:
    """Nombres `private`/`fileprivate` de un archivo que un preview copiado a otro archivo ya no podría usar."""
    depth = _depths(masked)
    symbols: Set[str] = set()
    for match in DECLARATION.finditer(masked):
        if match.group(1) == "fileprivate" or depth[match.start()] == 0:
            symbols.add(match.group(2))
    for extension in EXTENSION.finditer(masked):
        if depth[extension.start()] != 0:
            continue
        try:
            close = matching_bracket(masked, extension.end() - 1)
        except SwiftSyntaxError:
            continue
        for member in MEMBER.finditer(masked, extension.end(), close):
            if depth[member.start()] == 1:
                symbols.add(member.group(1))
    return symbols


def _depths(masked: str) -> List[int]:
    depths: List[int] = []
    depth = 0
    for char in masked:
        if char == "}":
            depth = max(depth - 1, 0)
        depths.append(depth)
        if char == "{":
            depth += 1
    return depths
