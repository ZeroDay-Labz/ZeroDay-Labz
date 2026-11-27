#!/usr/bin/env python3
"""Generate the animated, clickable Currently reversing SVG.

Writes a small typed-out panel: three rows (target, last touch, status) with
SMIL clip-path reveal, the target repo name clickable. The updater script
calls this with the latest data; the output is inlined into README.md between
<!--CURR_REV_START--> / <!--CURR_REV_END--> markers.

Run: python scripts/make_currently_reversing.py <repo> <ago>
"""
from pathlib import Path
from html import escape
import sys

OWNER = "ZeroDay-Labz"

# Visual
FONT_SIZE = 15
LINE_HEIGHT = 26
CHAR_WIDTH = 9
LEFT_PAD = 24
TOP_PAD = 26
BG = "#0d1117"
FRAME = "#161b22"
LABEL = "#FF5E5B"
VALUE = "#e6edf3"
GREEN = "#3fb950"
DIM = "#8b949e"
RULE = "#30363d"
URL = "#79c0ff"

STAGGER = 0.4
PER_LINE_DUR = 0.9
HOLD = 4.0


def anchor(href, inner):
    return f'<a xlink:href="{escape(href)}" href="{escape(href)}" target="_blank" rel="noopener">{inner}</a>'


def build(repo: str, ago: str) -> str:
    repo = repo or "waiting for push"
    ago = ago or ""
    url = f"https://github.com/{OWNER}/{repo}"

    rows = [
        ("target",     repo, True),
        ("last touch", ago,  False),
        ("status",     "active", False),
    ]
    n = len(rows)
    width = 720
    height = int(TOP_PAD * 2 + n * LINE_HEIGHT + 20)

    cycle = STAGGER * (n - 1) + PER_LINE_DUR + HOLD

    defs = []
    body = []
    label_x = LEFT_PAD + 14
    value_x = LEFT_PAD + 14 + 14 * CHAR_WIDTH   # labels aligned to ~14 chars

    # Decorative green left bar
    body.append(f'<rect x="0" y="0" width="4" height="100%" fill="{GREEN}"/>')

    for i, (label, value, clickable) in enumerate(rows):
        y = TOP_PAD + i * LINE_HEIGHT
        begin = round(STAGGER * i, 2)
        cid = f"cr{i}"
        defs.append(
            f'<clipPath id="{cid}"><rect x="0" y="{y - LINE_HEIGHT + 4}" '
            f'height="{LINE_HEIGHT}" width="0">'
            f'<animate attributeName="width" from="0" to="{width}" '
            f'begin="{begin}s;loop_cr.end+{begin}s" dur="{PER_LINE_DUR}s" fill="freeze"/>'
            f'<animate attributeName="width" from="{width}" to="0" '
            f'begin="loop_cr.begin" dur="0.01s" fill="freeze"/>'
            f'</rect></clipPath>'
        )
        label_svg = f'<text x="{label_x}" y="{y}" class="label">{escape(label.ljust(12))}</text>'
        if clickable:
            value_svg = anchor(url, f'<text x="{value_x}" y="{y}" class="value" text-decoration="underline">{escape(value)}</text>')
        else:
            value_svg = f'<text x="{value_x}" y="{y}" class="value">{escape(value)}</text>'
        body.append(f'<g clip-path="url(#{cid})">{label_svg}{value_svg}</g>')

    loop_driver = (
        f'<rect x="-10" y="-10" width="1" height="1" fill="none">'
        f'<animate id="loop_cr" attributeName="x" from="-10" to="-10" dur="{cycle}s" '
        f'begin="0s;loop_cr.end" repeatCount="1"/>'
        f'</rect>'
    )

    style = (
        f"text{{font-family:'JetBrains Mono','Fira Code','DejaVu Sans Mono',monospace;"
        f"font-size:{FONT_SIZE}px;white-space:pre}}"
        f".label{{fill:{LABEL};font-weight:700}}"
        f".value{{fill:{VALUE}}}"
        f"a{{cursor:pointer}}"
    )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="Currently reversing: {escape(repo)} {escape(ago)}">'
        f'<style>{style}</style>'
        f'<defs>{"".join(defs)}</defs>'
        f'<rect x="0" y="0" width="100%" height="100%" fill="{BG}" rx="6"/>'
        f'<rect x="0" y="0" width="100%" height="100%" fill="none" stroke="{RULE}" stroke-width="1" rx="6"/>'
        f'{loop_driver}'
        f'{"".join(body)}'
        f'</svg>'
    )
    return svg


if __name__ == "__main__":
    repo = sys.argv[1] if len(sys.argv) > 1 else ""
    ago = sys.argv[2] if len(sys.argv) > 2 else ""
    svg = build(repo, ago)
    out = Path(__file__).resolve().parent.parent / "assets" / "currently-reversing.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    sys.stdout.write(svg)
