#!/usr/bin/env python3
"""Check a Markdown note and its embedded images.

The nearest .quiet and .obsidian directories identify the target apps.
Quiet displays HTML as code and cannot render SVG wiki embeds. Obsidian
strips inline style blocks, which can leave diagrams without colors.

Usage:
    python3 check_note.py "/path/to/library/folder/note.md"
    python3 check_note.py "/path/to/library/folder/note.md" --quiet
"""

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

RESET, RED, YELLOW, GREEN, DIM = "\033[0m", "\033[31m", "\033[33m", "\033[32m", "\033[2m"


class Report:
    def __init__(self, quiet=False):
        self.errors = []
        self.warnings = []
        self.oks = []
        self.quiet = quiet

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def ok(self, msg):
        self.oks.append(msg)

    def render(self):
        if not self.quiet:
            for m in self.oks:
                print(f"{GREEN}  OK{RESET}   {m}")
        for m in self.warnings:
            print(f"{YELLOW}  Warning{RESET} {m}")
        for m in self.errors:
            print(f"{RED}  Error{RESET} {m}")
        print()
        if self.errors:
            print(f"{RED}Errors: {len(self.errors)}{RESET}, warnings: {len(self.warnings)}")
            return 1
        if self.warnings:
            print(f"{YELLOW}Warnings: {len(self.warnings)}{RESET} — review before continuing")
            return 0
        print(f"{GREEN}No issues found{RESET}")
        return 0


def find_library(note_dir):
    """Return the nearest marked ancestor and its apps, or the note directory and an empty set."""
    for parent in [note_dir, *note_dir.parents]:
        apps = {name for name, marker in (("quiet", ".quiet"), ("obsidian", ".obsidian")) if (parent / marker).is_dir()}
        if apps:
            return parent, apps
    return note_dir, set()


def check_inline_html(text, rep):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    if re.search(r"<svg\b", body):
        rep.error(
            "Inline <svg> found. Quiet displays HTML as code. Obsidian removes <style>, "
            "which can leave the image black. Save a standalone SVG and embed its PNG copy."
        )
    if re.search(r"<style\b", body):
        rep.error("Inline <style> found. Note apps may ignore these styles. Use Markdown instead.")


EMBED_WIKI = re.compile(r"!\[\[([^\]|]+?)(?:\|[^\]]*)?\]\]")
EMBED_MD = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")


def check_embeds(text, note_path, library_root, apps, rep):
    """Report missing embeds and return standalone SVGs and the sources of embedded PNGs."""
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    targets = [t.strip() for t in EMBED_WIKI.findall(body)]
    targets += [unquote(t) for t in EMBED_MD.findall(body) if not re.match(r"[a-z]+://", t)]
    if not targets:
        return []

    note_dir = note_path.parent
    svg_sources = []
    for target in targets:
        candidates = [
            note_dir / target,
            note_dir / "attachments" / target,
            note_dir / "Attachments" / target,
            library_root / target,
        ]
        hit = next((c for c in candidates if c.is_file()), None)
        if hit is None and library_root != note_dir:
            matches = list(library_root.rglob(Path(target).name))
            hit = matches[0] if matches else None
        if hit is None:
            rep.error(f"Missing embed: {target}")
            continue
        rep.ok(f"Found embed: {target}")

        if hit.suffix.lower() == ".svg":
            svg_sources.append(hit)
            if "quiet" in apps:
                rep.error(
                    f"{hit.name}: Quiet cannot display SVG embeds. "
                    "Use svg_to_png.py to create a PNG and embed that file."
                )
        elif hit.suffix.lower() == ".png":
            source = hit.with_suffix(".svg")
            if source.is_file():
                svg_sources.append(source)
                if source.stat().st_mtime > hit.stat().st_mtime + 1:
                    rep.warn(f"{hit.name} is older than {source.name}. Run svg_to_png.py again.")
    return svg_sources


def check_svg_file(path, rep):
    try:
        raw = path.read_text(encoding="utf-8")
    except Exception as e:
        rep.error(f"Cannot read {path.name}: {e}")
        return

    # Examples in comments may refer to variables or markers the diagram never uses.
    s = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    name = path.name

    if "xmlns=" not in s:
        rep.error(f"{name}: Missing xmlns declaration for a standalone SVG.")

    used = set(re.findall(r"var\((--[a-z0-9-]+)\)", s))
    defined = set(re.findall(r"(--[a-z0-9-]+)\s*:", s))
    missing = used - defined
    if missing:
        rep.error(
            f"{name}: Undefined CSS variables {sorted(missing)}. "
            "Define them in the SVG <style> block to avoid black fills."
        )
    elif used:
        rep.ok(f"{name}: All CSS variables defined locally ({len(used)})")

    if used and "prefers-color-scheme" not in s:
        rep.warn(f"{name}: No dark mode overrides. Contrast may be low in dark themes.")

    if re.search(r"<text\b", s) and "font-family" not in s:
        rep.warn(f"{name}: Set font-family for <text>. A standalone SVG cannot inherit the note font.")

    if "viewBox" not in s:
        rep.warn(f"{name}: Missing viewBox. The diagram may scale incorrectly.")

    marker_ids = set(re.findall(r'<marker[^>]*\bid="([^"]+)"', s))
    marker_refs = set(re.findall(r"url\(#([^)]+)\)", s))
    dangling = marker_refs - marker_ids - set(re.findall(r'\bid="([^"]+)"', s))
    if dangling:
        rep.error(f"{name}: Unresolved url(#...) references {sorted(dangling)}")


# CommonMark cannot close emphasis between punctuation and a following letter,
# as in a Korean particle immediately after a parenthesized term.
EMPHASIS_BREAK = re.compile(r"\*\*[^*\n]*[.,!?;:)\]}\"'’”]\*\*(?=[0-9A-Za-z가-힣])")


def check_emphasis(text, rep):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    hits = []
    for m in EMPHASIS_BREAK.finditer(body):
        line_no = body[: m.start()].count("\n") + 1
        hits.append((line_no, m.group(0)[-30:]))
    if hits:
        sample = "; ".join(f"line {ln} …{frag}" for ln, frag in hits[:4])
        more = f" and {len(hits) - 4} more" if len(hits) > 4 else ""
        rep.warn(
            f"Possible emphasis errors: {len(hits)} ({sample}{more}). "
            "Closing ** between punctuation and a letter may appear literally. "
            "Add a space after ** or move the particle inside the emphasis."
        )
    else:
        rep.ok("No emphasis issues found")


def check_frontmatter(text, rep):
    if not text.startswith("---\n"):
        rep.warn("Missing frontmatter. Add a title and tags to help with search and organization.")
        return
    end = text.find("\n---", 4)
    if end == -1:
        rep.error("Missing closing frontmatter delimiter (---).")
        return
    fm = text[4:end]
    if re.search(r"^\s*<", fm, re.M) or "</" in fm:
        rep.error("HTML found in frontmatter. Move it into the body.")
    else:
        rep.ok("Valid frontmatter delimiters")


def main():
    ap = argparse.ArgumentParser(description="Check a Markdown note and its embedded images")
    ap.add_argument("note", help="Path to the Markdown file")
    ap.add_argument("--quiet", action="store_true", help="Hide successful checks")
    args = ap.parse_args()

    note_path = Path(args.note).expanduser()
    if not note_path.is_file():
        print(f"{RED}File not found:{RESET} {note_path}")
        return 2

    text = note_path.read_text(encoding="utf-8")
    rep = Report(quiet=args.quiet)

    print(f"\n{DIM}Checking{RESET} {note_path.name}  ({len(text):,} characters)\n")

    library_root, apps = find_library(note_path.parent)
    rep.ok(f"Library apps: {', '.join(sorted(apps)) if apps else 'no marker directories'}")

    check_frontmatter(text, rep)
    check_inline_html(text, rep)
    # Quiet renders emphasis after punctuation. Keep the warning for Obsidian and unknown libraries.
    if "obsidian" in apps or not apps:
        check_emphasis(text, rep)
    for svg in dict.fromkeys(check_embeds(text, note_path, library_root, apps, rep)):
        check_svg_file(svg, rep)

    return rep.render()


if __name__ == "__main__":
    sys.exit(main())
