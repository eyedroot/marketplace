#!/usr/bin/env python3
"""Extract inline SVGs from HTML as standalone files.

Copy color variables from the page so fills such as var(--accent) still work
after extraction. Dark colors remain in a prefers-color-scheme block.

Usage:
    python3 extract_svg.py source.html --out-dir "/path/to/library/folder/Attachments"
    python3 extract_svg.py source.html --out-dir ./attachments --prefix fig --names flow,pkce
"""

import argparse
import re
import sys
from pathlib import Path

SVG_CLASS_HINT = re.compile(r"(?:^|\s|,)(?:svg\s+)?(text|\.lbl[a-z-]*|\.num|\.head)\b")


def parse_css_blocks(html):
    """Return light and dark variables separately, plus reusable SVG text rules."""
    styles = re.findall(r"<style[^>]*>(.*?)</style>", html, re.S)
    css = "\n".join(styles)
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

    light_vars, dark_vars = {}, {}

    for m in re.finditer(r"(?::root|\[data-theme=[\"']light[\"']\])[^{]*\{([^}]*)\}", css):
        for name, val in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+)", m.group(1)):
            light_vars.setdefault(name, val.strip())

    # Some pages switch themes with a data attribute, others with a media query.
    dark_src = ""
    for m in re.finditer(r"@media\s*\([^)]*prefers-color-scheme\s*:\s*dark[^)]*\)\s*\{", css):
        start = m.end()
        depth, i = 1, start
        while i < len(css) and depth:
            depth += (css[i] == "{") - (css[i] == "}")
            i += 1
        dark_src += css[start : i - 1]
    for m in re.finditer(r"\[data-theme=[\"']dark[\"']\][^{]*\{([^}]*)\}", css):
        dark_src += m.group(1)
    for name, val in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+)", dark_src):
        dark_vars.setdefault(name, val.strip())

    svg_rules = []
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        sel_clean = sel.strip()
        if SVG_CLASS_HINT.search(sel_clean) and "--" not in body:
            # 'svg text' -> 'text', '.oauth-guide svg .lbl' -> '.lbl'
            simple = re.sub(r"^.*\bsvg\s+", "", sel_clean).strip()
            simple = re.sub(r"^\.[a-z0-9-]+\s+", "", simple).strip()
            if simple:
                svg_rules.append(f"{simple}{{{body.strip()}}}")

    return light_vars, dark_vars, svg_rules


def strip_alpha(color):
    """Drop the alpha channel to keep dark colors predictable over transparent backgrounds."""
    m = re.fullmatch(r"#([0-9a-fA-F]{6})[0-9a-fA-F]{2}", color.strip())
    return f"#{m.group(1)}" if m else color


def build_style(light, dark, rules, used_vars):
    keep_l = {k: v for k, v in light.items() if k in used_vars}
    keep_d = {k: strip_alpha(v) for k, v in dark.items() if k in used_vars}
    # Unspecified dark colors inherit the light declaration.
    lines = ["<style>"]
    if keep_l:
        decls = ";".join(f"{k}:{v}" for k, v in sorted(keep_l.items()))
        lines.append(f"svg{{{decls}}}")
    if keep_d:
        decls = ";".join(f"{k}:{v}" for k, v in sorted(keep_d.items()))
        lines.append(f"@media (prefers-color-scheme:dark){{svg{{{decls}}}}}")
    if not any("font-family" in r for r in rules):
        lines.append('text{font-family:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace}')
    lines.extend(rules)
    lines.append("</style>")
    return "\n".join(lines)


def slugify(text, fallback):
    s = re.sub(r"[^a-zA-Z0-9가-힣]+", "-", text or "").strip("-").lower()
    return s[:48] or fallback


def guess_name(html, svg, index, auto=False):
    """Use short numbered names unless the caller opts into potentially long descriptive labels."""
    if not auto:
        return f"fig{index}"
    label = re.search(r'aria-label="([^"]+)"', svg)
    if label:
        return slugify(label.group(1), f"fig{index}")[:32].rstrip("-")
    pos = html.find(svg)
    tail = html[pos + len(svg) : pos + len(svg) + 400]
    cap = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", tail, re.S)
    if cap:
        plain = re.sub(r"<[^>]+>", "", cap.group(1))
        return slugify(plain, f"fig{index}")[:32].rstrip("-")
    return f"fig{index}"


def main():
    ap = argparse.ArgumentParser(description="Extract inline SVGs from HTML as standalone files")
    ap.add_argument("html", help="Path to the source HTML")
    ap.add_argument("--out-dir", required=True, help="Output directory, usually the note attachment folder")
    ap.add_argument("--prefix", default="", help="Filename prefix, such as oauth")
    ap.add_argument("--names", default="", help="Comma-separated basenames in document order")
    ap.add_argument("--no-background", action="store_true", help="Omit the background rectangle")
    ap.add_argument("--auto-name", action="store_true", help="Use aria-label or figcaption instead of fig1, fig2, …")
    args = ap.parse_args()

    src = Path(args.html).expanduser()
    if not src.is_file():
        print(f"File not found: {src}")
        return 2
    html = src.read_text(encoding="utf-8")

    out_dir = Path(args.out_dir).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)

    light, dark, rules = parse_css_blocks(html)
    svgs = re.findall(r"<svg\b.*?</svg>", html, re.S)
    if not svgs:
        print("No inline SVGs found.")
        return 1

    given = [n.strip() for n in args.names.split(",") if n.strip()]
    print(f"\nExtracting SVGs ({len(svgs)}) to {out_dir}\n")
    written = []

    for i, svg in enumerate(svgs, 1):
        used = set(re.findall(r"var\((--[a-z0-9-]+)\)", svg))
        style = build_style(light, dark, rules, used)

        vb = re.search(r'viewBox="([-\d.\s]+)"', svg)
        bg = ""
        if vb and not args.no_background:
            x, y, w, h = (float(v) for v in vb.group(1).split())
            fill = "var(--card)" if "--card" in light else "var(--paper)"
            if fill.strip("var(-)") not in [k.strip("-") for k in light]:
                fill = "#f8fafa"
            bg = f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}"/>\n'
            # The new background can introduce a variable absent from the original drawing.
            used |= set(re.findall(r"var\((--[a-z0-9-]+)\)", bg))
            style = build_style(light, dark, rules, used)

        open_end = svg.index(">") + 1
        head = svg[:open_end]
        if "xmlns=" not in head:
            head = head.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        out = f'<?xml version="1.0" encoding="UTF-8"?>\n{head}\n{style}\n{bg}{svg[open_end:]}\n'

        base = given[i - 1] if i <= len(given) else guess_name(html, svg, i, auto=args.auto_name)
        fname = f"{args.prefix}-{base}.svg" if args.prefix else f"{base}.svg"
        path = out_dir / fname
        path.write_text(out, encoding="utf-8")
        written.append(fname)

        missing = used - set(light) - set(dark)
        flag = f"  Missing variables: {sorted(missing)}" if missing else ""
        print(f"  {i}. {fname}{flag}")

    print("\nSVG embeds for Obsidian only. Convert to PNG for Quiet.\n")
    for f in written:
        print(f"  ![[{f}]]")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
