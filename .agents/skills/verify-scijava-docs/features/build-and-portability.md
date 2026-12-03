# Build and CommonMark portability

Every change to `docs/` passes the CommonMark portability linter (rejecting PyMdown-only and MkDocs-only syntax), builds cleanly with Zensical, and stages static passthrough assets into `site/` without errors.

## Sub-features

- `portability-lint` passes `scripts/check_markdown.py docs` with zero non-portable PyMdown constructs (`!!!`, `===`, `--8<--`, `attr_list`, `==mark==`, `^^ins^^`, `++keys++`, `:emoji:`, or `icon:` front matter).
- `zensical-clean-build` builds `site/` with `uvx zensical build --clean` reporting `No issues found`.
- `static-staging` stages `CNAME`, `favicon.png`, `roi-model/`, and `scijava-common/` into `site/` via `scripts/stage_static.py` and confirms all required outputs exist.

## How to get to it (user POV)

- Run the documented local verification commands from `README.md` or `CONTRIBUTING.md`, or open a pull request on GitHub where `.github/workflows/docs.yml` runs the same sequence.

## Driving it with verify_site.py

Preconditions:

- `uv` is available on `PATH`.
- Working directory is the repository root (`scijava.github.io`).

Steps:

- **Run full build pipeline.** Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py build`. Confirm exit code `0` and stdout lines: `OK: <N> Markdown file(s) passed CommonMark portability checks.`, `No issues found`, and `OK: Staged CNAME, favicon.png, roi-model, scijava-common into site/.`.
- **Confirm readiness via doctor.** Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py doctor`. Confirm `"ready": true` and exit code `0`.

## Gotchas

- On Windows, bare `python` may resolve to the Microsoft Store alias instead of a real interpreter; always invoke scripts through `uv run python` (or `verify_site.py build`).
- Passing `build` proves Markdown portability and static generation only; always follow `build` with `inspect` and visual PNG review whenever adding or editing diagrams.
