#!/usr/bin/env python3
"""Generate the animated ASCII portrait SVG for the profile README.

Reads the ASCII art embedded below and emits an SVG that types out line by line
using SMIL clip-path animations. GitHub plays this back in-place (no external
service, no camo sanitization issues) because SMIL is allowed inside <img>-
loaded SVGs.

Run: python scripts/make_ascii_portrait.py
Output: assets/ascii-portrait.svg
"""
from pathlib import Path
from html import escape

ART = """                   _wg@ga_
                _*S@@@@@@$g*_
             y*Dg@R$@@@@@$@@gDa_
          ,g$g@@A@@@@@@@@@A7R@@$@=_
      _.gR@@@R@~ W$@@@@@@@F`'@R@@@$Z*_
   _-ga@@@K_g@@.4@$y_Z~` ~TY $@gwH@@@g2=,
 -,aB@@@@My@@@@ ,_"`~F~=-.x@ A@@@WHR@@@@aZ+.
   "4$FF$ M@@@@,``  aggg   `_@@@@E bFR@@P~
    "=2T_@ "F#A#* y ~==F _ =@#@R~.jj`g~ '
       ' ~^===  ysF   a  7ay, ==o^T  `
             a4F~`` y ^y  `~PHa,
            `~.   :z"  `%    , '
              `'  ''..'. '  ~
                    `'`                     """

# Visual tuning
FONT_SIZE = 12
LINE_HEIGHT = 15
CHAR_WIDTH = 7.2       # monospace width at FONT_SIZE
LEFT_PAD = 20
TOP_PAD = 18
BG = "#0d1117"
FG = "#e6edf3"
CURSOR = "#FF5E5B"

# Typing timing
PER_LINE_DUR = 0.55    # seconds a line takes to reveal
STAGGER = 0.14         # seconds between line starts
HOLD = 2.5             # seconds to hold the finished image before looping
CURSOR_BLINK = 0.9     # seconds cursor on/off

def build() -> str:
    lines = ART.rstrip("\n").split("\n")
    n = len(lines)
    width = int(LEFT_PAD * 2 + max(len(l) for l in lines) * CHAR_WIDTH)
    height = int(TOP_PAD * 2 + n * LINE_HEIGHT)
    reveal_end = STAGGER * (n - 1) + PER_LINE_DUR
    cycle = reveal_end + HOLD

    defs = []
    texts = []
    # Per-line clip rects that grow left->right
    for i, line in enumerate(lines):
        line_w = int(len(line) * CHAR_WIDTH + 8)
        begin = round(STAGGER * i, 2)
        defs.append(
            f'<clipPath id="c{i}">'
            f'<rect x="{LEFT_PAD}" y="{TOP_PAD + i * LINE_HEIGHT - LINE_HEIGHT + 2}" '
            f'height="{LINE_HEIGHT}" width="0">'
            f'<animate attributeName="width" from="0" to="{line_w}" '
            f'begin="{begin}s;loop.end+{begin}s" dur="{PER_LINE_DUR}s" fill="freeze"/>'
            f'<animate attributeName="width" from="{line_w}" to="0" '
            f'begin="loop.begin" dur="0.01s" fill="freeze"/>'
            f'</rect></clipPath>'
        )
        y = TOP_PAD + i * LINE_HEIGHT
        txt = escape(line).replace(" ", "&#160;")
        texts.append(
            f'<text x="{LEFT_PAD}" y="{y}" clip-path="url(#c{i})">{txt}</text>'
        )

    # Cursor rides at the end of the last line that is currently typing
    cursor_x = LEFT_PAD + len(lines[-1].rstrip()) * CHAR_WIDTH + 4
    cursor_y = TOP_PAD + (n - 1) * LINE_HEIGHT - LINE_HEIGHT + 3
    cursor = (
        f'<rect x="{cursor_x}" y="{cursor_y}" width="{int(CHAR_WIDTH)}" '
        f'height="{LINE_HEIGHT}" fill="{CURSOR}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="{CURSOR_BLINK}s" '
        f'repeatCount="indefinite"/>'
        f'</rect>'
    )

    # Hidden rect whose <animate id="loop"> drives the restart cycle.
    loop_driver = (
        f'<rect x="-10" y="-10" width="1" height="1" fill="none">'
        f'<animate id="loop" attributeName="x" from="-10" to="-10" dur="{cycle}s" '
        f'begin="0s;loop.end" repeatCount="1"/>'
        f'</rect>'
    )

    style = (
        f".art{{font-family:'JetBrains Mono','Fira Code','DejaVu Sans Mono',"
        f"'Courier New',monospace;font-size:{FONT_SIZE}px;fill:{FG};"
        f"white-space:pre;letter-spacing:0;font-weight:500}}"
    )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="ZeroDay-Labz ASCII portrait">'
        f'<style>{style}</style>'
        f'<defs>{"".join(defs)}</defs>'
        f'<rect width="100%" height="100%" fill="{BG}" rx="6"/>'
        f'{loop_driver}'
        f'<g class="art">{"".join(texts)}</g>'
        f'{cursor}'
        f'</svg>'
    )
    return svg


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "ascii-portrait.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(), encoding="utf-8")
    print(f"wrote {out}")
