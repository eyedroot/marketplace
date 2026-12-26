#!/usr/bin/env python3
"""Create a standalone SVG with its own palette, arrowheads and text styles.

Replace the sample drawing under the Diagram content marker.

Usage:
    python3 svg_scaffold.py --out attachments/flow.svg --kind sequence
    python3 svg_scaffold.py --out attachments/cmp.svg --kind compare --width 920 --height 320
    python3 svg_scaffold.py --out attachments/arch.svg --kind blank --roles user,server,db
"""

import argparse
import sys
from pathlib import Path

# Separate palettes keep participant colors readable against both backgrounds.
PALETTE = {
    "light": {
        "ink": "#14202e", "ink-soft": "#43535f", "ink-faint": "#77858e",
        "paper": "#eef1f2", "card": "#f8fafa", "card-2": "#e4e9ea", "rule": "#cdd6d8",
        "r1": "#a8681c", "r2": "#4a5a8c", "r3": "#0f6e6a", "r4": "#5b7355", "danger": "#a83a2c",
        "r1-bg": "#f3e7d5", "r2-bg": "#e2e6f0", "r3-bg": "#d9e9e7", "r4-bg": "#e2e9df",
        "danger-bg": "#f2ddd9",
    },
    "dark": {
        "ink": "#dfe6e8", "ink-soft": "#a3b0b5", "ink-faint": "#74838a",
        "paper": "#0e1620", "card": "#16212c", "card-2": "#1e2b37", "rule": "#2c3b47",
        "r1": "#d9a05c", "r2": "#93a4d8", "r3": "#52b8af", "r4": "#9ab68f", "danger": "#dd7f6d",
        "r1-bg": "#33261e", "r2-bg": "#20263a", "r3-bg": "#123a37", "r4-bg": "#212f1e",
        "danger-bg": "#3a201b",
    },
}

FONT = 'ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace'


def style_block():
    def decls(theme):
        return ";".join(f"--{k}:{v}" for k, v in PALETTE[theme].items())

    return f"""<style>
svg{{{decls('light')}}}
@media (prefers-color-scheme:dark){{svg{{{decls('dark')}}}}}
text{{font-family:{FONT}}}
.lbl{{font-size:12.5px;fill:var(--ink)}}
.lbl-sm{{font-size:11px;fill:var(--ink-soft)}}
.lbl-xs{{font-size:10px;fill:var(--ink-faint)}}
.num{{font-size:10.5px;font-weight:600;fill:var(--card)}}
.head{{font-size:12.5px;font-weight:700}}
</style>"""


def markers():
    """Include all four participant markers so adding a lane later does not break arrowheads."""
    out = ["<defs>"]
    for i in range(1, 5):
        out.append(
            f'<marker id="a{i}" markerWidth="9" markerHeight="7" refX="8" refY="3.5" orient="auto">'
            f'<polygon points="0 0, 9 3.5, 0 7" fill="var(--r{i})"/></marker>'
        )
    out.append(
        '<marker id="ad" markerWidth="9" markerHeight="7" refX="8" refY="3.5" orient="auto">'
        '<polygon points="0 0, 9 3.5, 0 7" fill="var(--danger)"/></marker>'
    )
    out.append("</defs>")
    return "\n".join(out)


def sequence_body(roles, w, h):
    n = len(roles)
    margin, box_w, box_h = 40, 140, 46
    gap = (w - 2 * margin - box_w) / max(n - 1, 1)
    lines = ["<!-- Diagram content: lane headers and lifelines -->"]
    xs = []
    for i, role in enumerate(roles):
        x = margin + gap * i
        cx = x + box_w / 2
        xs.append(cx)
        ci = min(i + 1, 4)
        lines.append(
            f'<rect x="{x:g}" y="14" width="{box_w}" height="{box_h}" '
            f'fill="var(--r{ci}-bg)" stroke="var(--r{ci})" stroke-width="1.5"/>'
            f'<text class="head" x="{cx:g}" y="42" text-anchor="middle" fill="var(--r{ci})">{role}</text>'
        )
    for i, cx in enumerate(xs):
        ci = min(i + 1, 4)
        lines.append(
            f'<line x1="{cx:g}" y1="{14 + box_h}" x2="{cx:g}" y2="{h - 24}" '
            f'stroke="var(--r{ci})" stroke-width="1" stroke-dasharray="3 4" opacity="0.55"/>'
        )
    if len(xs) >= 2:
        y = 14 + box_h + 46
        lines += [
            "",
            "<!-- Repeat the numbered circle, arrow and label for each step. -->",
            f'<circle cx="{xs[0]:g}" cy="{y}" r="9" fill="var(--r1)"/>',
            f'<text class="num" x="{xs[0]:g}" y="{y + 4}" text-anchor="middle">1</text>',
            f'<line x1="{xs[0] + 12:g}" y1="{y}" x2="{xs[1] - 8:g}" y2="{y}" '
            f'stroke="var(--r1)" stroke-width="1.8" marker-end="url(#a1)"/>',
            f'<text class="lbl-sm" x="{(xs[0] + xs[1]) / 2:g}" y="{y - 8}" '
            f'text-anchor="middle" fill="var(--ink)">Step description</text>',
        ]
    return "\n".join(lines)


def compare_body(roles, w, h):
    pad, gap = 8, 44
    pw = (w - 2 * pad - gap) / 2
    lx, rx = pad, pad + pw + gap
    return f"""<!-- Diagram content: current behavior on the left, proposed behavior on the right -->
<rect x="{lx:g}" y="8" width="{pw:g}" height="{h - 16:g}" fill="var(--danger-bg)"
      stroke="var(--danger)" stroke-width="1" stroke-dasharray="4 3"/>
<text class="head" x="{lx + 18:g}" y="34" fill="var(--danger)">Current behavior</text>
<text class="lbl-xs" x="{lx + 18:g}" y="52" fill="var(--danger)">Summarize the problem</text>

<rect x="{rx:g}" y="8" width="{pw:g}" height="{h - 16:g}" fill="var(--r3-bg)"
      stroke="var(--r3)" stroke-width="1"/>
<text class="head" x="{rx + 18:g}" y="34" fill="var(--r3)">Proposed behavior</text>
<text class="lbl-xs" x="{rx + 18:g}" y="52" fill="var(--r3)">Summarize the improvement</text>

<!-- Align matching elements at the same height in both panels. -->"""


def blank_body(roles, w, h):
    # XML forbids consecutive hyphens in comments, so list CSS variable names on stdout.
    return """<desc>Draw the diagram below. The style block lists the colors and text classes.</desc>
<!-- Diagram content -->"""


BUILDERS = {"sequence": sequence_body, "compare": compare_body, "blank": blank_body}


def main():
    ap = argparse.ArgumentParser(description="Create a standalone SVG scaffold")
    ap.add_argument("--out", required=True, help="Output path (.svg)")
    ap.add_argument("--kind", default="blank", choices=sorted(BUILDERS), help="Diagram layout")
    ap.add_argument("--width", type=int, default=900)
    ap.add_argument("--height", type=int, default=460)
    ap.add_argument("--roles", default="User,Server", help="Comma-separated participant names for a sequence")
    ap.add_argument("--no-background", action="store_true")
    args = ap.parse_args()

    roles = [r.strip() for r in args.roles.split(",") if r.strip()] or ["User", "Server"]
    if len(roles) > 4:
        print("Four colors are available. Additional participants share var(--r4).", file=sys.stderr)

    w, h = args.width, args.height
    bg = "" if args.no_background else f'<rect x="0" y="0" width="{w}" height="{h}" fill="var(--card)"/>\n'
    body = BUILDERS[args.kind](roles, w, h)

    svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"
     role="img" aria-label="Describe the diagram here">
{style_block()}
{markers()}
{bg}{body}
</svg>
"""

    out = Path(args.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")

    print(f"Created: {out}  ({w}x{h}, {args.kind})")
    print(f"Convert to PNG:  python3 svg_to_png.py {out}")
    print(f"Embed:  ![]({out.parent.name}/{out.with_suffix('.png').name})")
    print("\nReplace the aria-label and edit the drawing below 'Diagram content'.\n")
    print("Available tokens")
    print("  Participants  var(--r1) var(--r2) var(--r3) var(--r4)   append -bg for backgrounds")
    print("  Warning       var(--danger) / var(--danger-bg)")
    print("  Text          var(--ink) var(--ink-soft) var(--ink-faint)")
    print("  Fills, lines  var(--card) var(--card-2) var(--rule)")
    print('  Arrowheads    marker-end="url(#a1)" … url(#a4), url(#ad)')
    print("  Text classes  .head .lbl .lbl-sm .lbl-xs .num")
    return 0


if __name__ == "__main__":
    sys.exit(main())
