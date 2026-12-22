#!/usr/bin/env python3
"""자립형 SVG를 PNG로 변환한다.

rsvg-convert는 CSS 변수(var(--x))를 해석하지 못해, 변수를 쓰는 SVG를 그대로
넘기면 색이 빠진 그림이 나온다. 이 스크립트는 SVG 내부 <style>에 정의된 변수를
실제 색으로 치환한 임시 사본을 만들어 변환한다. 원본 SVG는 바꾸지 않는다.

사용법:
    python svg_to_png.py Attachments/flow.svg
    python svg_to_png.py Attachments/flow.svg --theme dark --out Attachments/flow-dark.png
    python svg_to_png.py Attachments/*.svg --scale 2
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
    """변수 참조를 선택한 테마의 값으로 바꾼 SVG 문자열과, 값이 없는 변수 목록을 돌려준다."""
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
    # 변수 값이 다른 변수를 참조할 수 있어 더 바뀌지 않을 때까지 반복한다
    for _ in range(5):
        replaced = VAR_USE.sub(replace, flat)
        if replaced == flat:
            break
        flat = replaced

    # 다크 블록이 남아 있으면 변환기가 OS 설정에 따라 다시 적용할 수 있어 걷어낸다
    flat = DARK_BLOCK.sub("", flat)
    return flat, sorted(missing)


def convert(svg_path, out_path, theme, scale):
    flat, missing = flatten(svg_path.read_text(encoding="utf-8"), theme)
    if missing:
        print(f"오류 {svg_path.name}: 정의되지 않은 CSS 변수 {missing}", file=sys.stderr)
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
        print(f"오류 {svg_path.name}: {result.stderr.strip()}", file=sys.stderr)
        return False

    print(f"변환: {out_path}  ({theme}, {scale}x)")
    print(f"노트에 넣을 구문:  ![]({out_path.parent.name}/{out_path.name})")
    return True


def main():
    ap = argparse.ArgumentParser(description="자립형 SVG를 PNG로 변환")
    ap.add_argument("svg", nargs="+", help="변환할 .svg 파일")
    ap.add_argument("--out", help="저장 경로 (.png). 파일이 하나일 때만 사용. 기본: SVG와 같은 이름")
    ap.add_argument("--theme", default="light", choices=["light", "dark"])
    ap.add_argument("--scale", type=float, default=2, help="배율. 2면 가로세로 2배 픽셀")
    args = ap.parse_args()

    if shutil.which("rsvg-convert") is None:
        print("rsvg-convert가 없습니다. macOS: brew install librsvg", file=sys.stderr)
        return 2
    if args.out and len(args.svg) > 1:
        print("--out은 SVG가 하나일 때만 쓸 수 있습니다.", file=sys.stderr)
        return 2

    failed = 0
    for name in args.svg:
        svg_path = Path(name).expanduser()
        if not svg_path.is_file():
            print(f"오류: 파일을 찾을 수 없음 {svg_path}", file=sys.stderr)
            failed += 1
            continue
        out_path = Path(args.out).expanduser() if args.out else svg_path.with_suffix(".png")
        if not convert(svg_path, out_path, args.theme, args.scale):
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
