#!/usr/bin/env python3
"""Verify that Markdown docs stay portable to CommonMark plus fenced Mermaid.

Fails with a non-zero exit code if PyMdown-only or MkDocs-only syntax appears
outside fenced code blocks and inline code spans.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+\1")

FORBIDDEN_LINE_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "admonition",
        re.compile(r"^\s*(?:!!!|\?\?\?\+?)\s+\S"),
        "Use a plain blockquote (e.g. '> **Note:** ...') instead of admonitions.",
    ),
    (
        "content-tab",
        re.compile(r"""^\s*===\s+["']"""),
        "Use standard Markdown headings instead of PyMdown content tabs.",
    ),
    (
        "snippet-include",
        re.compile(r"^\s*--8<--"),
        "Do not use PyMdown snippet includes.",
    ),
    (
        "attr-list",
        re.compile(r"\{:[^{}\n]+\}|\{\s*[.#][A-Za-z0-9_-]+[^{}\n]*\}"),
        "Do not use attr_list braces ({ .class }, { #id }, {: ... }).",
    ),
    (
        "pymdown-mark",
        re.compile(r"(?<!=)==[^\s=][^=\n]*==(?!=)"),
        "Do not use PyMdown ==highlight== syntax; use **bold** instead.",
    ),
    (
        "pymdown-caret",
        re.compile(r"\^\^[^\s^][^\^\n]*\^\^"),
        "Do not use PyMdown ^^insert^^ syntax.",
    ),
    (
        "pymdown-keys",
        re.compile(r"\+\+[A-Za-z0-9_-]+(?:\+[A-Za-z0-9_-]+)*\+\+"),
        "Do not use PyMdown ++key++ syntax; use inline code instead.",
    ),
    (
        "emoji-shortcode",
        re.compile(r"(?:^|\s):[a-z][a-z0-9_-]{1,}:(?=\s|[.,;!?)]|$)"),
        "Do not use :emoji: or :icon: shortcodes.",
    ),
]

FRONT_MATTER_ICON_RE = re.compile(r"^\s*icon\s*:")


def strip_inline_code(line: str) -> str:
    """Replace inline code spans with spaces so literal examples are ignored."""
    return INLINE_CODE_RE.sub(" ", line)


def check_file(path: Path) -> list[str]:
    """Return a list of portability violation messages for one Markdown file."""
    violations: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()

    in_front_matter = len(lines) > 0 and lines[0].strip() == "---"
    fence_char: str | None = None
    fence_len = 0

    for lineno, raw_line in enumerate(lines, start=1):
        if in_front_matter:
            if lineno > 1 and raw_line.strip() == "---":
                in_front_matter = False
            elif FRONT_MATTER_ICON_RE.match(raw_line):
                violations.append(
                    f"{path}:{lineno}: front-matter-icon: "
                    "Do not use Zensical-specific 'icon:' front matter."
                )
            continue

        fence_match = FENCE_RE.match(raw_line)
        if fence_match:
            marker = fence_match.group(1)
            if fence_char is None:
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            if marker[0] == fence_char and len(marker) >= fence_len and raw_line.strip() == marker:
                fence_char = None
                fence_len = 0
                continue

        if fence_char is not None:
            continue

        cleaned = strip_inline_code(raw_line)
        for rule, pattern, advice in FORBIDDEN_LINE_PATTERNS:
            if pattern.search(cleaned):
                violations.append(f"{path}:{lineno}: {rule}: {advice}")

    return violations


def collect_markdown_files(targets: list[Path]) -> list[Path]:
    """Expand files and directories into a sorted list of Markdown paths."""
    files: list[Path] = []
    for target in targets:
        if target.is_file():
            files.append(target)
        elif target.is_dir():
            files.extend(sorted(target.rglob("*.md")))
        else:
            raise FileNotFoundError(f"Path not found: {target}")
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check Markdown files for non-portable PyMdown/MkDocs syntax."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        default=["docs"],
        help="Markdown files or directories to scan (default: docs).",
    )
    args = parser.parse_args(argv)

    files = collect_markdown_files([Path(p) for p in args.paths])
    violations: list[str] = []
    for md_file in files:
        violations.extend(check_file(md_file))

    if violations:
        for item in violations:
            print(item, file=sys.stderr)
        print(
            f"Found {len(violations)} portability violation(s) across {len(files)} file(s).",
            file=sys.stderr,
        )
        return 1

    print(f"OK: {len(files)} Markdown file(s) passed CommonMark portability checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
