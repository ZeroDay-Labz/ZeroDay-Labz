#!/usr/bin/env python3
"""Generate the fake `zdl --help` terminal SVG.

Styled like a real shell: prompt sigils in green, flags in cyan, command
names in brand yellow, prose in soft gray. Optional cursor at the end.

Run: python scripts/make_help_terminal.py
Output: assets/zdl-help.svg
"""
from pathlib import Path
from html import escape

# Visual
FONT_SIZE = 13
LINE_HEIGHT = 20
CHAR_WIDTH = 7.8
LEFT_PAD = 24
TOP_PAD = 22
BG = "#0d1117"
FRAME = "#161b22"

# Palette
PROMPT = "#3fb950"       # green $ sigil
FLAG = "#79c0ff"         # cyan for -h/--help
CMD = "#FFBC00"          # brand yellow for subcommand names
SECTION = "#FF5E5B"      # brand red for section headers
TEXT = "#c9d1d9"         # body
DIM = "#8b949e"          # dim gray for descriptions
URL = "#79c0ff"
RULE = "#30363d"

# Each element: (kind, text) -> kind styles the line.
#   blank, prompt_cmd, text, section, cmd_row, flag_row, url
LINES = [
    ("prompt_cmd",  ("zdl", "--help")),
    ("blank",       None),
    ("text",        "ZeroDay-Labz utility suite  //  Linux-first dev tools, security research."),
    ("blank",       None),
    ("section",     "USAGE"),
    ("text",        "    zdl <COMMAND> [OPTIONS]"),
    ("blank",       None),
    ("section",     "COMMANDS"),
    ("subsection",  "  Production"),
    ("cmd_row",     ("linkshot",            "screenshot, scrolling capture, screen recorder, OCR")),
    ("cmd_row",     ("voice-changer",       "realtime voice changer, PipeWire mic + CLAP plugin")),
    ("cmd_row",     ("driftwave",           "stream SoundCloud in your terminal")),
    ("cmd_row",     ("oxidesip",            "SIP softphone with scriptable patchbay")),
    ("cmd_row",     ("recode",              "terminal-native AI coding agent")),
    ("cmd_row",     ("soundboard",          "drag-drop soundboard, imports legacy .swf")),
    ("cmd_row",     ("ferromix",            "PipeWire / WirePlumber virtual mixer")),
    ("cmd_row",     ("piperbot",            "Discord TTS via Piper neural voices")),
    ("blank",       None),
    ("subsection",  "  Research"),
    ("cmd_row",     ("shrike",              "web security testing suite, runs Burp BApps")),
    ("cmd_row",     ("orbi960",             "NETGEAR Orbi IPQ807x firmware RE")),
    ("cmd_row",     ("tegrafuzz",           "Nintendo Switch RCM USB fuzzer")),
    ("cmd_row",     ("kryptos",             "Kryptos K4 cipher attacks")),
    ("cmd_row",     ("zdl-echo",            "DTMF / MF / SF telecom signaling toolkit")),
    ("blank",       None),
    ("subsection",  "  Experimental"),
    ("cmd_row",     ("shadowgrav",          "parallelized N-body gravity simulator")),
    ("blank",       None),
    ("section",     "OPTIONS"),
    ("flag_row",    ("-h, --help",          "show this message")),
    ("flag_row",    ("-v, --version",       "shipping")),
    ("flag_row",    ("    --ko-fi",         "support the work  //  ko-fi.com/J1G72BEMZJ")),
    ("blank",       None),
    ("url",         "github.com/ZeroDay-Labz"),
]

# Column where descriptions align (in chars)
CMD_COL = 24


def row(y, kind, data):
    if kind == "prompt_cmd":
        cmd, flag = data
        return (
            f'<text x="{LEFT_PAD}" y="{y}" class="prompt">$</text>'
            f'<text x="{LEFT_PAD + 2*CHAR_WIDTH}" y="{y}" class="text">'
            f'<tspan class="cmd">{escape(cmd)}</tspan> <tspan class="flag">{escape(flag)}</tspan>'
            f'</text>'
        )
    if kind == "text":
        return f'<text x="{LEFT_PAD}" y="{y}" class="text">{escape(data)}</text>'
    if kind == "section":
        return f'<text x="{LEFT_PAD}" y="{y}" class="section">{escape(data)}</text>'
    if kind == "subsection":
        return f'<text x="{LEFT_PAD}" y="{y}" class="subsection">{escape(data)}</text>'
    if kind == "cmd_row":
        name, desc = data
        desc_x = LEFT_PAD + CMD_COL * CHAR_WIDTH
        return (
            f'<text x="{LEFT_PAD + 4 * CHAR_WIDTH}" y="{y}" class="cmd">{escape(name)}</text>'
            f'<text x="{desc_x}" y="{y}" class="dim">{escape(desc)}</text>'
        )
    if kind == "flag_row":
        flag, desc = data
        desc_x = LEFT_PAD + CMD_COL * CHAR_WIDTH
        return (
            f'<text x="{LEFT_PAD + 4 * CHAR_WIDTH}" y="{y}" class="flag">{escape(flag)}</text>'
            f'<text x="{desc_x}" y="{y}" class="dim">{escape(desc)}</text>'
        )
    if kind == "url":
        return f'<text x="{LEFT_PAD}" y="{y}" class="text">learn more at <tspan class="url">{escape(data)}</tspan></text>'
    return ""


def build() -> str:
    n = len(LINES)
    max_cols = 90
    width = int(LEFT_PAD * 2 + max_cols * CHAR_WIDTH)
    height = int(TOP_PAD * 2 + n * LINE_HEIGHT)

    # Cursor blink on last prompt
    cursor_x = LEFT_PAD + 2 * CHAR_WIDTH  # right after '$'
    cursor_y = TOP_PAD - LINE_HEIGHT + 4
    _ = (cursor_x, cursor_y)

    body = []
    for i, (kind, data) in enumerate(LINES):
        if kind == "blank":
            continue
        y = TOP_PAD + i * LINE_HEIGHT
        body.append(row(y, kind, data))

    style = (
        f"text{{font-family:'JetBrains Mono','Fira Code','DejaVu Sans Mono',monospace;"
        f"font-size:{FONT_SIZE}px;white-space:pre;dominant-baseline:text-after-edge}}"
        f".prompt{{fill:{PROMPT};font-weight:700}}"
        f".cmd{{fill:{CMD};font-weight:600}}"
        f".flag{{fill:{FLAG};font-weight:600}}"
        f".section{{fill:{SECTION};font-weight:700;letter-spacing:1px}}"
        f".subsection{{fill:{TEXT};font-weight:700}}"
        f".text{{fill:{TEXT}}}"
        f".dim{{fill:{DIM}}}"
        f".url{{fill:{URL};text-decoration:underline}}"
    )

    # Window chrome (dots)
    dots = (
        f'<circle cx="18" cy="16" r="5" fill="#FF5E5B"/>'
        f'<circle cx="34" cy="16" r="5" fill="#FFBC00"/>'
        f'<circle cx="50" cy="16" r="5" fill="#3fb950"/>'
        f'<text x="{width/2}" y="20" text-anchor="middle" class="dim" font-size="11">zeroday-labz  :  ~/</text>'
    )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height + 32}" '
        f'viewBox="0 0 {width} {height + 32}" role="img" aria-label="zdl --help">'
        f'<style>{style}</style>'
        f'<rect x="0" y="0" width="100%" height="32" fill="{FRAME}" rx="8"/>'
        f'<rect x="0" y="24" width="100%" height="{height + 8}" fill="{BG}" rx="0"/>'
        f'<rect x="0" y="0" width="100%" height="{height + 32}" fill="none" stroke="{RULE}" stroke-width="1" rx="8"/>'
        f'{dots}'
        f'<g transform="translate(0, 32)">{"".join(body)}</g>'
        f'</svg>'
    )
    return svg


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "zdl-help.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(), encoding="utf-8")
    print(f"wrote {out}")
