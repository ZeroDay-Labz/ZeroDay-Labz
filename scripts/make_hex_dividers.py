#!/usr/bin/env python3
"""Render hex-dump-styled section dividers for the profile README.

Each divider is a short xxd-style block whose ASCII column spells out the
section name. Printed to stdout so you can paste blocks into README.md, or
imported by other tooling.

Run: python scripts/make_hex_dividers.py
"""
from typing import Iterable


def hexdump(text: str, width: int = 16, offset: int = 0) -> str:
    data = text.encode("utf-8")
    out_lines = []
    for i in range(0, len(data), width):
        chunk = data[i : i + width]
        hex_bytes = [f"{b:02x}" for b in chunk]
        # Pad to full width, then split across the midline gap.
        while len(hex_bytes) < width:
            hex_bytes.append("  ")
        left = " ".join(hex_bytes[: width // 2])
        right = " ".join(hex_bytes[width // 2 :])
        hex_col = f"{left}  {right}"
        ascii_col = "".join(chr(b) if 0x20 <= b < 0x7F else "." for b in chunk)
        ascii_col = ascii_col.ljust(width)
        addr = f"{offset + i:08x}"
        out_lines.append(f"{addr}  {hex_col}  |{ascii_col}|")
    return "\n".join(out_lines)


def divider(label: str) -> str:
    """A one or two line divider. Content pads to a round 16 bytes per line."""
    content = f"// {label}".ljust(16)
    return hexdump(content, width=16)


DIVIDERS = [
    "projects",
    "zdl --help",
    "currently reversing",
    "repository tree",
    "lab notes",
    "live stats",
    "stack",
    "support the research",
]


if __name__ == "__main__":
    for name in DIVIDERS:
        print(f"# {name}")
        print("```")
        print(divider(name))
        print("```")
        print()
