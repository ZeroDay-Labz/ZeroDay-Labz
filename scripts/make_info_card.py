#!/usr/bin/env python3
"""Generate the animated neofetch-style info card SVG for the profile README.

Emits a dark SVG with staggered typing reveals of label/value rows. Pair it
with assets/ascii-portrait.svg in the README for the classic ascii-profile-kit
layout.

Run: python scripts/make_info_card.py
Output: assets/info-card.svg
"""
from pathlib import Path
from html import escape

# Edit these rows to change the panel. Keep labels short.
HOST = "echo@zeroday-labz"
ROWS = [
    ("OS",         "Linux (Fedora, KDE Plasma on Wayland)"),
    ("Shell",      "rust"),
    ("Packages",   "17 public repos"),
    ("Focus",      "production tools + security research"),
    ("Runtime",    "pipewire, wayland, kde"),
    ("Build",      "cargo, ffmpeg, tesseract, bubblewrap"),
    ("Research",   "ghidra, gdb, binwalk, rizin"),
    ("Boundaries", "owner-authorized hardware only"),
    ("Telemetry",  "none"),
    ("Accounts",   "none"),
    ("License srv","none"),
    ("Uptime",     "since 2026-07-18"),
    ("Status",     "shipping"),
]

# Visual
FONT_SIZE = 13
LINE_HEIGHT = 20
LABEL_W_CH = 11               # columns for label
LABEL_SEP = " : "
CHAR_WIDTH = 7.8
LEFT_PAD = 22
TOP_PAD = 20
BG = "#0d1117"
HOST_COLOR = "#FFBC00"
LABEL_COLOR = "#FF5E5B"
VALUE_COLOR = "#e6edf3"
RULE_COLOR = "#30363d"

# Typing timing
HOST_DUR = 0.4
ROW_DUR = 0.35
STAGGER = 0.11
HOLD = 2.6


def build() -> str:
    total_lines = 2 + len(ROWS)       # host + rule + rows
    max_len = max(len(HOST), max(LABEL_W_CH + len(LABEL_SEP) + len(v) for _, v in ROWS))
    width = int(LEFT_PAD * 2 + max_len * CHAR_WIDTH)
    height = int(TOP_PAD * 2 + total_lines * LINE_HEIGHT)

    reveal_end = HOST_DUR + 0.2 + STAGGER * (len(ROWS) - 1) + ROW_DUR
    cycle = reveal_end + HOLD

    defs = []
    body = []

    # 1) Hostname line
    host_w = int(len(HOST) * CHAR_WIDTH + 10)
    defs.append(
        f'<clipPath id="host"><rect x="{LEFT_PAD}" y="{TOP_PAD - LINE_HEIGHT + 3}" '
        f'height="{LINE_HEIGHT}" width="0">'
        f'<animate attributeName="width" from="0" to="{host_w}" '
        f'begin="0s;loop.end" dur="{HOST_DUR}s" fill="freeze"/>'
        f'<animate attributeName="width" from="{host_w}" to="0" '
        f'begin="loop.begin" dur="0.01s" fill="freeze"/>'
        f'</rect></clipPath>'
    )
    body.append(
        f'<text x="{LEFT_PAD}" y="{TOP_PAD}" class="host" clip-path="url(#host)">'
        f'{escape(HOST)}</text>'
    )

    # 2) Rule line under the host
    rule_y = TOP_PAD + 6
    rule_right = width - LEFT_PAD
    body.append(
        f'<line x1="{LEFT_PAD}" y1="{rule_y}" x2="{LEFT_PAD}" y2="{rule_y}" '
        f'stroke="{RULE_COLOR}" stroke-width="1">'
        f'<animate attributeName="x2" from="{LEFT_PAD}" to="{rule_right}" '
        f'begin="{HOST_DUR + 0.05}s;loop.end+{HOST_DUR + 0.05}s" dur="0.4s" fill="freeze"/>'
        f'<animate attributeName="x2" from="{rule_right}" to="{LEFT_PAD}" '
        f'begin="loop.begin" dur="0.01s" fill="freeze"/>'
        f'</line>'
    )

    # 3) Rows
    row_start = HOST_DUR + 0.5
    for i, (label, value) in enumerate(ROWS):
        line = label.ljust(LABEL_W_CH) + LABEL_SEP + value
        line_w = int(len(line) * CHAR_WIDTH + 12)
        begin = round(row_start + STAGGER * i, 2)
        cid = f"row{i}"
        y = TOP_PAD + (i + 2) * LINE_HEIGHT     # +2 because host + rule
        defs.append(
            f'<clipPath id="{cid}"><rect x="{LEFT_PAD}" y="{y - LINE_HEIGHT + 3}" '
            f'height="{LINE_HEIGHT}" width="0">'
            f'<animate attributeName="width" from="0" to="{line_w}" '
            f'begin="{begin}s;loop.end+{begin}s" dur="{ROW_DUR}s" fill="freeze"/>'
            f'<animate attributeName="width" from="{line_w}" to="0" '
            f'begin="loop.begin" dur="0.01s" fill="freeze"/>'
            f'</rect></clipPath>'
        )
        # Split into colored label and value spans
        label_x = LEFT_PAD
        value_x = LEFT_PAD + (LABEL_W_CH + len(LABEL_SEP)) * CHAR_WIDTH
        body.append(
            f'<g clip-path="url(#{cid})">'
            f'<text x="{label_x}" y="{y}" class="label">'
            f'{escape(label.ljust(LABEL_W_CH))}<tspan class="sep">{escape(LABEL_SEP)}</tspan>'
            f'</text>'
            f'<text x="{value_x}" y="{y}" class="value">{escape(value)}</text>'
            f'</g>'
        )

    # Loop driver: an invisible <animate id="loop"> controls the restart cycle.
    loop_driver = (
        f'<rect x="-10" y="-10" width="1" height="1" fill="none">'
        f'<animate id="loop" attributeName="x" from="-10" to="-10" dur="{cycle}s" '
        f'begin="0s;loop.end" repeatCount="1"/>'
        f'</rect>'
    )

    style = (
        f"text{{font-family:'JetBrains Mono','Fira Code','DejaVu Sans Mono',monospace;"
        f"font-size:{FONT_SIZE}px;white-space:pre}}"
        f".host{{fill:{HOST_COLOR};font-weight:700}}"
        f".label{{fill:{LABEL_COLOR};font-weight:600}}"
        f".sep{{fill:{RULE_COLOR}}}"
        f".value{{fill:{VALUE_COLOR}}}"
    )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="ZeroDay-Labz info card">'
        f'<style>{style}</style>'
        f'<defs>{"".join(defs)}</defs>'
        f'<rect width="100%" height="100%" fill="{BG}" rx="6"/>'
        f'{loop_driver}'
        f'{"".join(body)}'
        f'</svg>'
    )
    return svg


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "info-card.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(), encoding="utf-8")
    print(f"wrote {out}")
