# scijava.org verification map

This directory is the maintained source for verifying user-facing behavior of the `scijava.org` documentation site. Read this index before running checks, then follow the matching feature file.

## Baseline preconditions

- Work from the repository root (`scijava.github.io`) where `zensical.toml`, `docs/`, `scripts/check_markdown.py`, and `scripts/stage_static.py` exist.
- Build a fresh `site/` output with `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py build`.
- Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py doctor` and require `"ready": true` before driving browser checks.
- Store evidence under a per-run directory outside the repo (such as `$env:TEMP\verify-scijava-docs\<run-id>` on Windows or `/tmp/verify-scijava-docs/<run-id>` on macOS and Linux) so runs stay isolated and never dirty `git status`.
- Never drive an interactive `uvx zensical serve` process on port `8000`; `verify_site.py` always starts and tears down its own ephemeral `127.0.0.1:0` server.

## Driving conventions

- Run every verification command literally via `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py <subcommand>`.
- Prefer ARIA roles, accessible names, and `data-md-*` component attributes over fragile positional selectors.
- For Mermaid diagrams, inspect **both** the quantitative metrics in `report.json` and the actual saved PNG screenshots opened with `read_file`.
- Never lower readability thresholds in `verify_site.py` to make an overcrowded diagram pass; redesign the diagram instead.

## Proof and skip reporting

- Visual proof for diagrams includes `report.json` metrics plus human-like visual review of both light and dark PNG screenshots (`diagrams/*.png` and `pages/*.png`).
- Build and portability proof includes stdout, stderr, and exit code from `build` (covering `check_markdown.py`, `zensical build --clean`, and `stage_static.py`).
- Interactive UI proof for search and theme toggle includes captured screenshots of the resulting UI state and structured JSON reports.
- Report any unreachable external check (for example, offline environment blocking `unpkg.com/mermaid@12`) explicitly as blocked rather than passing on partial checks.

## Feature entry contract

Each feature file starts with an H1 title and one paragraph describing the user-visible behavior, followed by four H2 sections in this order:

1. `Sub-features` lists short IDs with one line for each behavior.
2. `How to get to it (user POV)` lists every user entry point.
3. `Driving it with verify_site.py` starts with `Preconditions:` and pairs each action with an exact command and observable result.
4. `Gotchas` lists traps that can invalidate or mislead a verification run.

## Features

- [Mermaid diagrams and readability](./diagrams.md) covers SVG rendering, clickable links, quantitative layout checks, and visual screenshot inspection in light and dark themes.
- [Client-side search](./search.md) covers opening search, matching queries, empty states, and excluding legacy passthrough archives from `search.json`.
- [Navigation, themes, and legacy passthroughs](./navigation-and-passthrough.md) covers sidebar navigation, light/dark palette switching, `CNAME`, and unlinked `roi-model/` and `scijava-common/` routes.
- [Build and CommonMark portability](./build-and-portability.md) covers rejecting PyMdown-only syntax, building cleanly with Zensical, and staging static passthroughs.
