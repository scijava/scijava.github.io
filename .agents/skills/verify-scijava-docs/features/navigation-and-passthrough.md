# Navigation, themes, and legacy passthroughs

Maintainers browse handbook pages through the sidebar navigation, switch between light and dark themes, and rely on stable `CNAME` and legacy archive URLs (`roi-model/` and `scijava-common/scijava-common.html`) remaining live without appearing in the handbook navigation.

## Sub-features

- `nav-isolation` renders only pages declared in `zensical.toml` inside the `Navigation` sidebar, excluding `roi-model` and `scijava-common`.
- `theme-toggle` switches the document body palette to dark mode (`data-md-color-scheme="slate"`) via the header palette toggle.
- `cname-present` ensures `site/CNAME` contains `scijava.org` so GitHub Pages custom domain routing stays intact.
- `legacy-passthrough-http` serves `/roi-model/` and `/scijava-common/scijava-common.html` with HTTP 200 verbatim.

## How to get to it (user POV)

- Browse `/` and verify the left sidebar lists only handbook sections.
- Click the header theme toggle icon until dark mode (`slate`) activates.
- Visit `/roi-model/` and `/scijava-common/scijava-common.html` directly by URL.

## Driving it with verify_site.py

Preconditions:

- `site/` was freshly built via `verify_site.py build`.
- `verify_site.py doctor` reports `"ready": true`.

Steps:

- **Run passthrough, nav, and palette check.** Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py passthrough --out <EVIDENCE_DIR>`. Exits `0` and writes `<EVIDENCE_DIR>/passthrough-report.json` and `passthrough-dark-home.png`.
- **Confirm outputs.** Verify `cname == "scijava.org"`, HTTP `200` on `/`, `/search.json`, `/assets/scijava-icon.png`, `/roi-model/`, and `/scijava-common/scijava-common.html`, `"slate"` in `palette_schemes_observed`, and neither `roi-model` nor `scijava-common` in `nav_items`.
- **Inspect dark-mode screenshot.** Open `<EVIDENCE_DIR>/passthrough-dark-home.png` with `read_file` to verify header icon, sidebar text, and page chrome remain readable in dark mode.

## Gotchas

- Running `uvx zensical serve` serves only what Zensical builds from `docs/`; it does not run `scripts/stage_static.py`. Always run `verify_site.py build` before `passthrough` so `site/CNAME`, `site/roi-model/`, and `site/scijava-common/` are freshly staged.
- The palette form cycles through three radio states (`system`, `light`, `dark`), so toggling to dark mode may take one or two clicks depending on initial OS preference.
