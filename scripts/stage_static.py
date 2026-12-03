#!/usr/bin/env python3
"""Stage root static passthrough assets into the built Zensical site/ directory.

Keeping legacy HTML directories (roi-model/ and scijava-common/) at the
repository root avoids noisy Git file moves and prevents legacy Markdown files
inside scijava-common/ from leaking into the Zensical navigation or search index.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"

STATIC_FILES = ("CNAME", "favicon.png")
STATIC_DIRS = ()


def main() -> int:
    if not SITE_DIR.is_dir():
        print(
            f"ERROR: {SITE_DIR} does not exist. Run 'zensical build --clean' first.",
            file=sys.stderr,
        )
        return 1

    for filename in STATIC_FILES:
        src = ROOT / filename
        if not src.is_file():
            print(f"ERROR: Missing required static file: {src}", file=sys.stderr)
            return 1
        shutil.copy2(src, SITE_DIR / filename)

    for dirname in STATIC_DIRS:
        src = ROOT / dirname
        if not src.is_dir():
            print(f"ERROR: Missing required passthrough directory: {src}", file=sys.stderr)
            return 1
        dst = SITE_DIR / dirname
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)

    required_outputs = [
        SITE_DIR / "index.html",
        SITE_DIR / "search.json",
        SITE_DIR / "CNAME",
        SITE_DIR / "roi-model" / "index.html",
        SITE_DIR / "scijava-common" / "scijava-common.html",
    ]
    missing = [str(p) for p in required_outputs if not p.is_file()]
    if missing:
        print(f"ERROR: Built site is missing expected files: {', '.join(missing)}", file=sys.stderr)
        return 1

    print(
        f"OK: Staged {', '.join(STATIC_FILES + STATIC_DIRS)} into {SITE_DIR.name}/."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
