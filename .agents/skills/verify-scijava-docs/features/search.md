# Client-side search

Client-side search lets a maintainer find any documentation page or heading directly from the header search box without relying on external search accounts, while excluding legacy static passthrough archives.

## Sub-features

- `search-open` opens the search dialog from the header `Search` button.
- `search-match` returns matching documentation entries for a known term.
- `search-empty` shows zero matches for a term absent from the site.
- `search-isolation` confirms legacy `roi-model/` and `scijava-common/` files never leak into `site/search.json`.

## How to get to it (user POV)

- Click the `Search` button in the site header (or press `/` while focus is outside an input).
- Type a query such as `SciJava` to view matching results, or type a nonsense string to confirm the empty state.

## Driving it with verify_site.py

Preconditions:

- `site/` was freshly built via `verify_site.py build`.
- `verify_site.py doctor` reports `"ready": true`.

Steps:

- **Run automated search and index isolation check.** Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py search --query "SciJava" --empty-query "zzznomatch999" --out <EVIDENCE_DIR>`. Exits `0` and writes `<EVIDENCE_DIR>/search-report.json`, `search-match.png`, and `search-empty.png`.
- **Check observed state.** Confirm `legacy_index_leaks` is `[]`, `index_items >= 1`, `match_count >= 1`, and `empty_count == 0` in `search-report.json`.
- **Inspect proof screenshots.** Open `<EVIDENCE_DIR>/search-match.png` and `<EVIDENCE_DIR>/search-empty.png` with `read_file` to verify the search overlay renders results cleanly.

## Gotchas

- Moving `scijava-common/` into `docs/` causes Zensical to index legacy Markdown files inside `scijava-common/` into `search.json`. Always keep legacy archive directories at the repository root and stage them via `scripts/stage_static.py`.
- Search results populate asynchronously after typing; `verify_site.py` waits before capturing screenshots so empty captures do not race rendering.
