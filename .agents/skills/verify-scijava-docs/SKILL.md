---
name: verify-scijava-docs
description: "Verify the scijava.org Zensical documentation site end to end in headless Chromium: Markdown portability checks, clean build and static staging, client-side search, navigation, static passthrough URLs, and quantitative plus visual Mermaid diagram readability inspection. Use after any docs, diagram, theme, or build change in scijava/scijava.github.io."
---

# Verify scijava.org documentation

This skill verifies the built `scijava.org` static documentation site (`site/`) end to end using an isolated ephemeral HTTP server and headless Chromium driven by Playwright via `uv`. Every run checks both automated build/DOM correctness and visual Mermaid diagram readability.

Read [`features/README.md`](features/README.md) before driving individual journeys.

## Launch

Build the complete production artifact (`site/`) from `docs/` and stage root static passthrough files (`STATIC_FILES` and `STATIC_DIRS` in `scripts/stage_static.py`; currently `CNAME` and `favicon.png`):

```bash
uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py build
```

This runs three repo steps in sequence:

1. `uv run python scripts/check_markdown.py docs`
2. `uvx zensical build --clean`
3. `uv run python scripts/stage_static.py`

A run is ready when `build` exits `0` and prints `OK: Staged CNAME, favicon.png into site/.` (plus any `STATIC_DIRS` entries).

**Isolation:** `verify_site.py` starts its own temporary `http.server` bound to `127.0.0.1:0` (OS-assigned ephemeral port) for the duration of each `inspect`, `search`, or `passthrough` subcommand and shuts it down in a `finally` block. Concurrent verification runs do not collide, and a human preview running `uvx zensical serve` on port `8000` is never touched.

**Network note:** Zensical loads Mermaid v12 (`https://unpkg.com/mermaid@12/dist/mermaid.min.js`) at page render time, and Playwright launches the local Chrome or Edge binary over loopback. Run `verify_site.py` commands outside a network-restricted sandbox when running headless browser checks.

## Doctor

Run this read-only check first whenever a verification command fails or looks unexpected:

```bash
uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py doctor
```

`doctor` exits `0` and prints JSON with `"ready": true` when `uv`, `zensical.toml`, `scripts/check_markdown.py`, `scripts/stage_static.py`, all required files inside `site/`, and a launchable headless browser (`chrome`, `msedge`, or Playwright `chromium`) are present.

## Drive

Run all three runtime checks against the built `site/` directory, passing a shared `--out` evidence path (outside the repository, such as a per-run temp directory):

```bash
# 1. Inspect every built doc page and audit all Mermaid diagrams (light + dark)
uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py inspect --themes light,dark --out <EVIDENCE_DIR>

# 2. Verify client-side search UI and confirm static passthroughs stay out of search.json
uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py search --query "SciJava" --out <EVIDENCE_DIR>

# 3. Verify CNAME, unlinked static passthrough URLs, sidebar nav isolation, and dark-mode toggle
uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py passthrough --out <EVIDENCE_DIR>
```

Use `--page /path/` with `inspect` to iterate quickly on a single page (for example `--page /`).

### Mandatory visual diagram review

Automated metrics catch scaled-down text, dead whitespace, long cross-section pipes, clipped text, and syntax errors, but passing exit code `0` alone is not enough to declare a diagram readable.

After running `inspect`:

1. Read `<EVIDENCE_DIR>/report.json` and review every failure and warning.
2. Open **every** printed diagram PNG (`<EVIDENCE_DIR>/diagrams/*-light.png` and `*-dark.png`) and full-page PNG (`<EVIDENCE_DIR>/pages/*-light.png`) using your image-reading tool (`read_file`).
3. Judge every diagram against these human-readability criteria:
   - **Full-width legibility:** Text reads comfortably at desktop article width without squinting (no shrunk diagrams caused by putting independent subgraphs side by side).
   - **Balanced whitespace:** No large empty quadrants or sprawling canvas caused by asymmetric cluster placement.
   - **Local, direct edges:** Arrows are short and follow one clear direction; no long L-shaped pipes crossing empty space between sections. If cross-section arrows force sprawl, split sections into separate focused diagrams and remove the cross-section pipes.
   - **Clean labels:** Repository and service names do not wrap awkwardly mid-name; no overlapping edge labels; no clipped boxes.
   - **Theme contrast:** Nodes, borders, edge labels, and clickable links stay readable in both light (`default`) and dark (`slate`) palettes.
4. If either the automated metrics or your visual review flags a readability issue, treat the check as **failed** and iterate on the diagram before shipping. Never weaken thresholds in `verify_site.py` to force a pass.

## Evidence

By default, each command writes durable proof artifacts under `<OS_TEMP>/verify-scijava-docs/<UTC-timestamp>-<pid>/` (or the explicit `--out <EVIDENCE_DIR>` path), outside the Git working tree:

- `report.json`: per-page HTTP status, console errors, failed local requests, Mermaid SVG metrics (`scale`, `effectiveFontPx`, `quadCov`, `totalCov`, `longestEdges`, `linkCount`, `clippedNodes`), and all failures and warnings.
- `diagrams/<page>-diagram-<N>-<theme>.png`: high-DPI (`2x`) crop of every rendered Mermaid diagram in each theme.
- `pages/<page>-<theme>.png`: full-page desktop render showing diagrams in real column context.
- `search-report.json`, `search-match.png`, `search-empty.png`: search UI action and result proof.
- `passthrough-report.json`, `passthrough-dark-home.png`: `CNAME`, passthrough HTTP 200 status, nav isolation, and palette toggle proof.

Proof standards:

- Exercise the built site through a real HTTP server and real headless browser, never by grepping raw Markdown or trusting `<pre class="mermaid">` HTML alone.
- Record the exact command, exit code, `report.json` path, and inspected PNG paths in your verification summary.
- When `inspect` flags a diagram, quote the exact measured metrics (for example `scale`, `effectiveFontPx`, `quadCov`, and `longestEdges`) alongside your visual observation from the PNG.

## Cleanup

`verify_site.py` tears down its own browser process, browser context, and ephemeral HTTP server inside `finally` blocks when each subcommand finishes. Never kill `chrome`, `msedge`, or `zensical` processes by name.

Evidence files in `<EVIDENCE_DIR>` survive teardown so reviewers and follow-up turns can inspect screenshots and `report.json`. Do not delete `<EVIDENCE_DIR>` during cleanup.

## Helpers

- [`.agents/skills/verify-scijava-docs/scripts/verify_site.py`](scripts/verify_site.py): zero-install Playwright + ephemeral HTTP verification runner executed with `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py <doctor|build|inspect|search|passthrough>`.
