#!/usr/bin/env python3
"""Convert standalone SVGs to PNG without modifying the sources.

Unresolved CSS variables can leave rsvg-convert output without colors.
Apply the selected palette to a temporary copy before invoking the renderer.

Usage:
    python3 svg_to_png.py Attachments/flow.svg
    python3 svg_to_png.py Attachments/flow.svg --theme dark --out Attachments/flow-dark.png
    python3 svg_to_png.py Attachments/*.svg --scale 2
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VAR_DECL = re.compile(r"(--[A-Za-z0-9-]+)\s*:\s*([^;}]+)")
VAR_USE = re.compile(r"var\(\s*(--[A-Za-z0-9-]+)\s*(?:,\s*([^)]+))?\)")
DARK_BLOCK = re.compile(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{((?:[^{}]|\{[^{}]*\})*)\}", re.S)


def flatten(svg_text, theme):
    """Return the SVG with the selected palette applied and a sorted list of unresolved variables."""
    style = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", svg_text, re.S))
    dark_css = "\n".join(DARK_BLOCK.findall(style))
    light_css = DARK_BLOCK.sub("", style)

    values = {name: value.strip() for name, value in VAR_DECL.findall(light_css)}
    if theme == "dark":
        values.update({name: value.strip() for name, value in VAR_DECL.findall(dark_css)})

    missing = set()

    def replace(match):
        name, fallback = match.group(1), match.group(2)
        if name in values:
            return values[name]
        if fallback:
            return fallback.strip()
        missing.add(name)
        return match.group(0)

    flat = svg_text
    # Variables can reference other variables. Bound the passes in case of cycles.
    for _ in range(5):
        replaced = VAR_USE.sub(replace, flat)
        if replaced == flat:
            break
        flat = replaced

    # Prevent the renderer from reapplying the system theme over the selected palette.
    flat = DARK_BLOCK.sub("", flat)
    return flat, sorted(missing)


def convert(svg_path, out_path, theme, scale):
    flat, missing = flatten(svg_path.read_text(encoding="utf-8"), theme)
    if missing:
        print(f"Error in {svg_path.name}: undefined CSS variables {missing}", file=sys.stderr)
        return False

    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8", delete=False) as tmp:
        tmp.write(flat)
        tmp_path = Path(tmp.name)
    try:
        result = subprocess.run(
            ["rsvg-convert", "-z", str(scale), str(tmp_path), "-o", str(out_path)],
            capture_output=True,
            text=True,
        )
    finally:
        tmp_path.unlink(missing_ok=True)

    if result.returncode != 0:
        print(f"Error in {svg_path.name}: {result.stderr.strip()}", file=sys.stderr)
        return False

    print(f"Converted: {out_path}  ({theme}, {scale}x)")
    print(f"Embed:  ![]({out_path.parent.name}/{out_path.name})")
    return True


def main():
    ap = argparse.ArgumentParser(description="Convert standalone SVGs to PNG")
    ap.add_argument("svg", nargs="+", help="SVG files to convert")
    ap.add_argument("--out", help="PNG path for a single SVG. Defaults to the source basename.")
    ap.add_argument("--theme", default="light", choices=["light", "dark"])
    ap.add_argument("--scale", type=float, default=2, help="Scale factor. The default doubles both dimensions.")
    args = ap.parse_args()

    if shutil.which("rsvg-convert") is None:
        print("rsvg-convert is missing. On macOS, run brew install librsvg.", file=sys.stderr)
        return 2
    if args.out and len(args.svg) > 1:
        print("--out requires a single input SVG.", file=sys.stderr)
        return 2

    failed = 0
    for name in args.svg:
        svg_path = Path(name).expanduser()
        if not svg_path.is_file():
            print(f"Error: file not found {svg_path}", file=sys.stderr)
            failed += 1
            continue
        out_path = Path(args.out).expanduser() if args.out else svg_path.with_suffix(".png")
        if not convert(svg_path, out_path, args.theme, args.scale):
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
