from __future__ import annotations

from typing import List

PAIRS = {"(": ")", "{": "}", "[": "]"}


class SwiftSyntaxError(Exception):
    pass


def mask(source: str) -> str:
    """Devuelve el código con comentarios y literales de texto en blanco, conservando posiciones."""
    masker = _VitrinaMasker(source)
    masker.code(0, inside_interpolation=False)
    return "".join(masker.output)


def matching_bracket(masked: str, opener: int) -> int:
    closer = PAIRS[masked[opener]]
    depth = 0
    for index in range(opener, len(masked)):
        char = masked[index]
        if char == masked[opener]:
            depth += 1
        elif char == closer:
            depth -= 1
            if depth == 0:
                return index
    raise SwiftSyntaxError(f"'{masked[opener]}' sin cerrar")


def skip_whitespace(masked: str, index: int) -> int:
    while index < len(masked) and masked[index].isspace():
        index += 1
    return index


class _VitrinaMasker:
    def __init__(self, source: str) -> None:
        self.source = source
        self.output: List[str] = list(source)

    def blank(self, start: int, end: int) -> None:
        for index in range(start, min(end, len(self.source))):
            if self.output[index] != "\n":
                self.output[index] = " "

    def code(self, index: int, inside_interpolation: bool) -> int:
        source = self.source
        depth = 0
        while index < len(source):
            char = source[index]
            if source.startswith("//", index):
                end = source.find("\n", index)
                end = len(source) if end == -1 else end
                self.blank(index, end)
                index = end
            elif source.startswith("/*", index):
                index = self.block_comment(index)
            elif char == "#" or char == '"':
                hashes = 0
                while source.startswith("#", index + hashes):
                    hashes += 1
                if source.startswith('"', index + hashes):
                    index = self.string(index, hashes)
                else:
                    index += max(hashes, 1)
            elif inside_interpolation and char == "(":
                depth += 1
                index += 1
            elif inside_interpolation and char == ")":
                if depth == 0:
                    return index + 1
                depth -= 1
                index += 1
            else:
                index += 1
        return index

    def block_comment(self, start: int) -> int:
        source = self.source
        depth = 0
        index = start
        while index < len(source):
            if source.startswith("/*", index):
                depth += 1
                index += 2
            elif source.startswith("*/", index):
                depth -= 1
                index += 2
                if depth == 0:
                    break
            else:
                index += 1
        self.blank(start, index)
        return index

    def string(self, start: int, hashes: int) -> int:
        source = self.source
        index = start + hashes
        multiline = source.startswith('"""', index)
        delimiter = ('"""' if multiline else '"') + "#" * hashes
        index += 3 if multiline else 1
        segment_start = start
        escape = "\\" + "#" * hashes
        while index < len(source):
            if source.startswith(escape + "(", index):
                self.blank(segment_start, index)
                index = self.code(index + len(escape) + 1, inside_interpolation=True)
                segment_start = index
            elif source.startswith(escape, index):
                index += len(escape) + 1
            elif source.startswith(delimiter, index):
                index += len(delimiter)
                break
            elif not multiline and source[index] == "\n":
                break
            else:
                index += 1
        self.blank(segment_start, index)
        return index
