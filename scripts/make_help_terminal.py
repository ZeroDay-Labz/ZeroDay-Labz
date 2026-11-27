#!/usr/bin/env python3
"""Generate the animated, clickable `zdl --help` SVG for the profile README.

Output is designed to be INLINED directly into README.md (between
<!--ZDL_HELP_START--> / <!--ZDL_HELP_END--> markers) so <a xlink:href> tags
remain clickable and the SMIL typing animations play back in-browser. If the
SVG is instead served via <img src>, clicks won't fire (GitHub renders img-
loaded SVG as a flat image).

The --version row is dynamic: pass `last_repo` and `ago` to override. The
updater script rebuilds this file plus re-stamps the inlined copy in the
README on each run.

Run: python scripts/make_help_terminal.py [last_repo] [ago]
     python scripts/make_help_terminal.py                      # uses defaults
     python scripts/make_help_terminal.py tegra-fuzz "1d ago"

Writes: assets/zdl-help.svg (standalone file, used as a fallback).
Prints: the SVG text to stdout for the updater to splice into README.
"""
from pathlib import Path
from html import escape
import sys

OWNER = "ZeroDay-Labz"
REPO_URLS = {
    "linkshot":      f"https://github.com/{OWNER}/linkshot",
    "voice-changer": f"https://github.com/{OWNER}/voice-changer",
    "driftwave":     f"https://github.com/{OWNER}/driftwave",
    "oxidesip":      f"https://github.com/{OWNER}/OxideSip",
    "recode":        f"https://github.com/{OWNER}/Re-Code",
    "soundboard":    f"https://github.com/{OWNER}/ultimate-soundboard",
    "ferromix":      f"https://github.com/{OWNER}/ferromix2",
    "piperbot":      f"https://github.com/{OWNER}/discord-piper-fedora",
    "shrike":        f"https://github.com/{OWNER}/Shrike",
    "orbi960":       f"https://github.com/{OWNER}/orbi960-research",
    "tegrafuzz":     f"https://github.com/{OWNER}/tegra-fuzz",
    "kryptos":       f"https://github.com/{OWNER}/kryptos-k4",
    "zdl-echo":      f"https://github.com/{OWNER}/ZDL-Echo",
    "shadowgrav":    f"https://github.com/{OWNER}/shadowgrav",
}
KOFI_URL = "https://ko-fi.com/J1G72BEMZJ"
PROFILE_URL = f"https://github.com/{OWNER}"

# Row kinds and content (-h, --help removed; -v, --version is dynamic)
def build_lines(last_repo: str, ago: str):
    return [
        ("prompt_cmd",  ("zdl", "--help")),
        ("blank",       None),
        ("text",        "ZeroDay-Labz utility suite  //  Linux-first dev tools, security research."),
        ("blank",       None),
        ("section",     "USAGE"),
        ("text",        "    zdl <COMMAND> [OPTIONS]"),
        ("blank",       None),
        ("section",     "COMMANDS"),
        ("subsection",  "  Production"),
        ("cmd_row",     ("linkshot",      "screenshot, scrolling capture, screen recorder, OCR")),
        ("cmd_row",     ("voice-changer", "realtime voice changer, PipeWire mic + CLAP plugin")),
        ("cmd_row",     ("driftwave",     "stream SoundCloud in your terminal")),
        ("cmd_row",     ("oxidesip",      "SIP softphone with scriptable patchbay")),
        ("cmd_row",     ("recode",        "terminal-native AI coding agent")),
        ("cmd_row",     ("soundboard",    "drag-drop soundboard, imports legacy .swf")),
        ("cmd_row",     ("ferromix",      "PipeWire / WirePlumber virtual mixer")),
        ("cmd_row",     ("piperbot",      "Discord TTS via Piper neural voices")),
        ("blank",       None),
        ("subsection",  "  Research"),
        ("cmd_row",     ("shrike",        "web security testing suite, runs Burp BApps")),
        ("cmd_row",     ("orbi960",       "NETGEAR Orbi IPQ807x firmware RE")),
        ("cmd_row",     ("tegrafuzz",     "Nintendo Switch RCM USB fuzzer")),
        ("cmd_row",     ("kryptos",       "Kryptos K4 cipher attacks")),
        ("cmd_row",     ("zdl-echo",      "DTMF / MF / SF telecom signaling toolkit")),
        ("blank",       None),
        ("subsection",  "  Experimental"),
        ("cmd_row",     ("shadowgrav",    "parallelized N-body gravity simulator")),
        ("blank",       None),
        ("section",     "OPTIONS"),
        ("version_row", (last_repo, ago)),
        ("flag_row",    ("    --ko-fi",   "support the work  //  ko-fi.com/J1G72BEMZJ", KOFI_URL)),
        ("blank",       None),
        ("url",         PROFILE_URL),
    ]

# Visual
FONT_SIZE = 13
LINE_HEIGHT = 20
CHAR_WIDTH = 7.8
LEFT_PAD = 24
TOP_PAD = 22
BG = "#0d1117"
FRAME = "#161b22"

PROMPT = "#3fb950"
FLAG = "#79c0ff"
CMD = "#FFBC00"
SECTION = "#FF5E5B"
TEXT = "#c9d1d9"
DIM = "#8b949e"
URL = "#79c0ff"
RULE = "#30363d"

CMD_COL = 24
STAGGER = 0.08
PER_LINE_DUR = 0.35
HOLD = 4.0


def anchor(href: str, inner: str) -> str:
    return (
        f'<a xlink:href="{escape(href)}" href="{escape(href)}" target="_blank" '
        f'rel="noopener">{inner}</a>'
    )


def row_elements(y, kind, data):
    if kind == "prompt_cmd":
        cmd, flag = data
        return (
            f'<text x="{LEFT_PAD}" y="{y}" class="prompt">$</text>'
            f'<text x="{LEFT_PAD + 2*CHAR_WIDTH}" y="{y}">'
            f'<tspan class="cmd">{escape(cmd)}</tspan>'
            f'<tspan class="dim"> </tspan>'
            f'<tspan class="flag">{escape(flag)}</tspan>'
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
        url = REPO_URLS.get(name, PROFILE_URL)
        desc_x = LEFT_PAD + CMD_COL * CHAR_WIDTH
        name_text = f'<text x="{LEFT_PAD + 4*CHAR_WIDTH}" y="{y}" class="cmd">{escape(name)}</text>'
        return (
            anchor(url, name_text)
            + f'<text x="{desc_x}" y="{y}" class="dim">{escape(desc)}</text>'
        )
    if kind == "flag_row":
        flag, desc, url = data
        desc_x = LEFT_PAD + CMD_COL * CHAR_WIDTH
        # The --ko-fi word inside the flag is clickable
        parts = flag.split("--ko-fi")
        if len(parts) == 2 and url:
            flag_svg = (
                f'<text x="{LEFT_PAD + 4*CHAR_WIDTH}" y="{y}" class="flag">'
                f'<tspan>{escape(parts[0])}</tspan>'
                f'<tspan>--</tspan>'
                f'</text>'
                + anchor(url, f'<text x="{LEFT_PAD + 4*CHAR_WIDTH + len(parts[0] + "--")*CHAR_WIDTH}" y="{y}" class="flag" text-decoration="underline">ko-fi</text>')
            )
        else:
            flag_svg = f'<text x="{LEFT_PAD + 4*CHAR_WIDTH}" y="{y}" class="flag">{escape(flag)}</text>'
        return flag_svg + f'<text x="{desc_x}" y="{y}" class="dim">{escape(desc)}</text>'
    if kind == "version_row":
        last_repo, ago = data
        # Static label on the left, dynamic repo link in the middle, "ago" dim suffix
        label = "-v, --version"
        desc_x = LEFT_PAD + CMD_COL * CHAR_WIDTH
        url = REPO_URLS.get(last_repo, f"https://github.com/{OWNER}/{last_repo}")
        left = (
            f'<text x="{LEFT_PAD + 4*CHAR_WIDTH}" y="{y}" class="flag">{escape(label)}</text>'
        )
        # Marker lets the updater swap the dynamic chunk without regenerating the whole SVG.
        repo_link = anchor(url, f'<text x="{desc_x}" y="{y}" class="cmd">{escape(last_repo)}</text>')
        ago_text = f'<text x="{desc_x + (len(last_repo)+2)*CHAR_WIDTH}" y="{y}" class="dim">{escape(ago)}</text>'
        return left + "<!--V_START-->" + repo_link + ago_text + "<!--V_END-->"
    if kind == "url":
        name = data.replace("https://", "")
        return (
            f'<text x="{LEFT_PAD}" y="{y}" class="text">learn more at </text>'
            + anchor(data, f'<text x="{LEFT_PAD + 14*CHAR_WIDTH}" y="{y}" class="url">{escape(name)}</text>')
        )
    return ""


def build(last_repo: str = "shipping", ago: str = "") -> str:
    lines = build_lines(last_repo, ago)
    n = len(lines)
    max_cols = 90
    width = int(LEFT_PAD * 2 + max_cols * CHAR_WIDTH)
    height = int(TOP_PAD * 2 + n * LINE_HEIGHT)

    reveal_end = STAGGER * (n - 1) + PER_LINE_DUR
    cycle = reveal_end + HOLD

    defs = []
    body = []
    for i, (kind, data) in enumerate(lines):
        y = TOP_PAD + i * LINE_HEIGHT
        if kind == "blank":
            continue
        # Clip path per row for typing reveal
        row_w = width - LEFT_PAD
        begin = round(STAGGER * i, 2)
        cid = f"zh{i}"
        defs.append(
            f'<clipPath id="{cid}"><rect x="0" y="{y - LINE_HEIGHT + 4}" '
            f'height="{LINE_HEIGHT}" width="0">'
            f'<animate attributeName="width" from="0" to="{row_w + LEFT_PAD}" '
            f'begin="{begin}s;loop_h.end+{begin}s" dur="{PER_LINE_DUR}s" fill="freeze"/>'
            f'<animate attributeName="width" from="{row_w + LEFT_PAD}" to="0" '
            f'begin="loop_h.begin" dur="0.01s" fill="freeze"/>'
            f'</rect></clipPath>'
        )
        elems = row_elements(y, kind, data)
        body.append(f'<g clip-path="url(#{cid})">{elems}</g>')

    loop_driver = (
        f'<rect x="-10" y="-10" width="1" height="1" fill="none">'
        f'<animate id="loop_h" attributeName="x" from="-10" to="-10" dur="{cycle}s" '
        f'begin="0s;loop_h.end" repeatCount="1"/>'
        f'</rect>'
    )

    # Blinking cursor on the first line while prompt types
    cursor = (
        f'<rect x="{LEFT_PAD + 12*CHAR_WIDTH}" y="{TOP_PAD - LINE_HEIGHT + 5}" '
        f'width="{int(CHAR_WIDTH)}" height="{LINE_HEIGHT - 4}" fill="{PROMPT}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/>'
        f'</rect>'
    )

    style = (
        f"text{{font-family:'JetBrains Mono','Fira Code','DejaVu Sans Mono',monospace;"
        f"font-size:{FONT_SIZE}px;white-space:pre}}"
        f".prompt{{fill:{PROMPT};font-weight:700}}"
        f".cmd{{fill:{CMD};font-weight:600}}"
        f".flag{{fill:{FLAG};font-weight:600}}"
        f".section{{fill:{SECTION};font-weight:700;letter-spacing:1px}}"
        f".subsection{{fill:{TEXT};font-weight:700}}"
        f".text{{fill:{TEXT}}}"
        f".dim{{fill:{DIM}}}"
        f".url{{fill:{URL};text-decoration:underline}}"
        f"a{{cursor:pointer}}"
    )

    dots = (
        f'<circle cx="18" cy="16" r="5" fill="#FF5E5B"/>'
        f'<circle cx="34" cy="16" r="5" fill="#FFBC00"/>'
        f'<circle cx="50" cy="16" r="5" fill="#3fb950"/>'
        f'<text x="{width/2}" y="20" text-anchor="middle" class="dim" font-size="11">zeroday-labz  :  ~/</text>'
    )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{height + 32}" viewBox="0 0 {width} {height + 32}" '
        f'role="img" aria-label="zdl --help">'
        f'<style>{style}</style>'
        f'<defs>{"".join(defs)}</defs>'
        f'<rect x="0" y="0" width="100%" height="32" fill="{FRAME}" rx="8"/>'
        f'<rect x="0" y="24" width="100%" height="{height + 8}" fill="{BG}"/>'
        f'<rect x="0" y="0" width="100%" height="{height + 32}" fill="none" '
        f'stroke="{RULE}" stroke-width="1" rx="8"/>'
        f'{dots}'
        f'{loop_driver}'
        f'<g transform="translate(0, 32)">{"".join(body)}</g>'
        f'{cursor}'
        f'</svg>'
    )
    return svg


if __name__ == "__main__":
    last_repo = sys.argv[1] if len(sys.argv) > 1 else "shipping"
    ago = sys.argv[2] if len(sys.argv) > 2 else ""
    svg = build(last_repo, ago)
    # Save file (for fallback / local preview)
    out = Path(__file__).resolve().parent.parent / "assets" / "zdl-help.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    # Also print to stdout so the updater can splice into README
    sys.stdout.write(svg)
