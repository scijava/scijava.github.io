#!/usr/bin/env python3
"""Stage root static passthrough assets into the built Zensical site/ directory.

STATIC_FILES and STATIC_DIRS live at the repository root and are copied into
site/ verbatim, outside the Zensical navigation and search index. STATIC_DIRS
is empty for now, but available for any future non-Zensical static content.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"

STATIC_FILES: tuple[str, ...] = ("CNAME", "favicon.png")
STATIC_DIRS: tuple[str, ...] = ()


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

    required_files = [SITE_DIR / "index.html", SITE_DIR / "search.json"]
    required_files += [SITE_DIR / name for name in STATIC_FILES]
    missing = [str(p) for p in required_files if not p.is_file()]
    missing += [str(SITE_DIR / d) for d in STATIC_DIRS if not (SITE_DIR / d).is_dir()]
    if missing:
        print(f"ERROR: Built site is missing expected files: {', '.join(missing)}", file=sys.stderr)
        return 1

    print(f"OK: Staged {', '.join(STATIC_FILES + STATIC_DIRS)} into {SITE_DIR.name}/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
