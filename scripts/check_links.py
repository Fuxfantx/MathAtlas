#!/usr/bin/env python3
"""Check MathAtlas for broken relative Markdown links and stale repository names.

Usage: python3 scripts/check_links.py [--root PATH]
Exit code 0 when clean, 1 when a broken link, stale name, or invalid JSON is found.
External links are not fetched; only local repository paths are checked.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_SCHEMES = ("http://", "https://", "mailto:", "tel:", "#", "data:")
SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules", "scripts"}
TEXT_SUFFIXES = {".md", ".txt", ".yml", ".yaml", ".cff"}
MOJIBAKE = ("鈥", "鈩", "鈭", "�", "Ã", "Â", "â€", "ï¿½", "\ufffd")
STALE_MARKER = re.compile(
    r"\b(TODO|TBD|FIXME|XXX|lorem|placeholder)\b|占位|待补|待定|\bN/A\b", re.I
)


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def check_file(path: Path, root: Path) -> list[str]:
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in LINK_RE.finditer(line):
            target = match.group(1).strip()
            if not target or target.startswith(SKIP_SCHEMES):
                continue
            # Strip an optional title and a fragment; Markdown allows both.
            target = target.split(" ", 1)[0].split("#", 1)[0]
            if not target:
                continue
            target = unquote(target)
            if target.startswith("/"):
                resolved = (root / target.lstrip("/")).resolve()
            else:
                resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                problems.append(f"{path.relative_to(root)}:{lineno}: link escapes repository: {target}")
                continue
            if not resolved.exists():
                problems.append(f"{path.relative_to(root)}:{lineno}: missing link target: {target}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if not (root / "README.md").exists():
        print(f"error: {root} does not look like MathAtlas (no README.md)", file=sys.stderr)
        return 1

    problems: list[str] = []
    for md in iter_markdown(root):
        problems.extend(check_file(md, root))
        text = md.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), 1):
            # The old name may legitimately appear inside a code span, for example the
            # migration check in CONTRIBUTING.md. Flag only prose occurrences.
            if "math-tech-atlas" in line and "`" not in line and "grep" not in line:
                problems.append(
                    f"{md.relative_to(root)}:{lineno}: stale repository name 'math-tech-atlas'"
                )

    for json_path in sorted(root.rglob("*.json")):
        try:
            json.loads(json_path.read_text(encoding="utf-8"))
        except Exception as exc:
            problems.append(f"{json_path.relative_to(root)}: invalid JSON: {exc}")

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            problems.append(f"{path.relative_to(root)}: UTF-8 BOM present")
        if b"\r\n" in raw:
            problems.append(f"{path.relative_to(root)}: CRLF line ending present")
        text = raw.decode("utf-8")
        for marker in MOJIBAKE:
            if marker in text:
                problems.append(f"{path.relative_to(root)}: mojibake marker {marker!r}")
        for lineno, line in enumerate(text.splitlines(), 1):
            if STALE_MARKER.search(line):
                problems.append(
                    f"{path.relative_to(root)}:{lineno}: unresolved marker or placeholder"
                )

    if problems:
        print(f"FAIL: {len(problems)} problem(s)")
        for problem in problems:
            print(" -", problem)
        return 1
    print(f"OK: {len(list(iter_markdown(root)))} Markdown files, links and JSON valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
