from __future__ import annotations

import json
import os
import re
import textwrap
import unicodedata
from typing import Dict, List

from .config import VitrinaConfig
from .scanner import VitrinaPreview, VitrinaScan

BASE_IMPORTS = ["Foundation", "SwiftUI", "Testing", "Vitrina", "VitrinaRecorder"]

HEADER = "// Generado por vitrina.py scan. No editar a mano."

TEMPLATE = """{header}

{imports}

enum VitrinaGenerated {{
    static let outputDirectory = URL(fileURLWithPath: #filePath)
        .deletingLastPathComponent()
        .appendingPathComponent({output})
        .standardizedFileURL

    @MainActor
    static let entries: [VitrinaEntry] = [
{entries}
    ]
}}

@Suite("Vitrina")
struct VitrinaCapture {{
    @Test @MainActor
    func record() throws {{
        try VitrinaRecorder(outputDirectory: VitrinaGenerated.outputDirectory).record(VitrinaGenerated.entries)
    }}
}}
"""

ENTRY = """VitrinaEntry(
    id: {id},
    name: {name},
    file: {file},
    line: {line},
    metadata: VitrinaMetadata({metadata})
) {{
{body}
}},"""


def generate(config: VitrinaConfig, scan: VitrinaScan) -> str:
    identifiers: Dict[str, int] = {}
    entries = [_entry(config, preview, _identifier(preview, identifiers)) for preview in scan.previews]
    return TEMPLATE.format(
        header=HEADER,
        imports=_imports(config, scan.imports),
        output=_literal(os.path.relpath(config.capture_directory, config.generated.parent)),
        entries=textwrap.indent("\n".join(entries), " " * 8),
    )


def write(config: VitrinaConfig, scan: VitrinaScan) -> None:
    config.generated.parent.mkdir(parents=True, exist_ok=True)
    config.generated.write_text(generate(config, scan), encoding="utf-8")


def _imports(config: VitrinaConfig, extra: List[str]) -> str:
    modules = BASE_IMPORTS + [module for module in extra if module not in BASE_IMPORTS]
    lines = [f"import {module}" for module in modules]
    lines.append(f"@testable import {config.module}")
    return "\n".join(lines)


def _entry(config: VitrinaConfig, preview: VitrinaPreview, identifier: str) -> str:
    return ENTRY.format(
        id=_literal(identifier),
        name=_literal(preview.name),
        file=_literal(str(preview.file.relative_to(config.root))),
        line=preview.line,
        metadata=preview.metadata,
        body=textwrap.indent(preview.body, " " * 4),
    )


def _identifier(preview: VitrinaPreview, used: Dict[str, int]) -> str:
    base = f"{_slug(preview.file.stem)}-{_slug(preview.name)}"
    used[base] = used.get(base, 0) + 1
    return base if used[base] == 1 else f"{base}-{used[base]}"


def _slug(text: str) -> str:
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-") or "preview"


def _literal(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)
