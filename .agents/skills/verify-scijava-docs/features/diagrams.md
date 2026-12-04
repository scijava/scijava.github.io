# Mermaid diagrams and readability

Mermaid diagrams render inline as crisp, clickable SVGs inside the article reading column in both light and dark modes, sized and structured so a maintainer can scan every label and edge without squinting or tracing long cross-section pipes.

## Sub-features

- `diagram-render` renders every fenced `mermaid` block into an SVG with zero syntax errors or console errors.
- `diagram-scale` keeps rendered diagram scale (`>= 0.72x`) and effective node font size (`>= 11.5px`) comfortable inside Zensical's ~688px desktop reading column.
- `diagram-balance` avoids sprawling multi-subgraph layouts that leave empty quadrants (`< 5%` coverage) or wasted canvas (`< 45%` occupied coverage).
- `diagram-routing` flags long cross-section pipes (`> 65%` of diagram span or `> 450px` with detour ratio `> 1.45x`) that indicate sections should be split into separate diagrams.
- `diagram-links` verifies clickable `click` nodes exist inside the SVG and any relative handbook links resolve with HTTP 200.
- `diagram-centered` verifies every diagram narrower than the reading column is horizontally centered (`centerOffsetPx <= 8px`).
- `diagram-visual-review` requires opening light and dark PNG screenshots with an image viewer to judge real human readability.

## How to get to it (user POV)

- Open any handbook page containing a fenced `mermaid` diagram (starting with `/` for the ecosystem map) in a desktop browser (`1280px` width).
- Toggle between light (`default`) and dark (`slate`) palettes in the site header and confirm diagram contrast stays legible.
- Click a diagram node to open its handbook guide page or linked repository.

## Driving it with verify_site.py

Preconditions:

- `site/` was freshly built via `verify_site.py build`.
- `verify_site.py doctor` reports `"ready": true`.
- Outbound HTTPS access to `unpkg.com` is available so Zensical's Mermaid v12 runtime loads.

Steps:

- **Inspect all pages and diagrams.** Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py inspect --themes light,dark --out <EVIDENCE_DIR>`. The command prints the path to `report.json` and every saved PNG under `<EVIDENCE_DIR>/diagrams/`, and exits `0` only if every page renders cleanly with zero console errors, zero broken relative SVG links, and zero diagram readability failures.
- **Inspect one page while iterating.** Run `uv run --with playwright python .agents/skills/verify-scijava-docs/scripts/verify_site.py inspect --page / --themes light,dark --out <EVIDENCE_DIR>`. Faster targeted loop for refining a single diagram.
- **Review quantitative metrics.** Open `<EVIDENCE_DIR>/report.json` and check `scale`, `effectiveFontPx`, `quadCov`, `totalCov`, `longestEdges`, `clippedNodes`, `wrappedNodes`, and `linkCount` for each diagram.
- **Perform mandatory visual inspection.** Open every `<EVIDENCE_DIR>/diagrams/*-light.png`, `<EVIDENCE_DIR>/diagrams/*-dark.png`, and `<EVIDENCE_DIR>/pages/*-light.png` with `read_file`. Confirm text is crisp at reading size, whitespace is balanced, arrows are direct and local, labels do not wrap awkwardly, and dark-mode contrast is clean.
- **Iterate when flagged.** If either `report.json` exits non-zero or visual inspection finds sprawl, long cross-section lines, or cramped text, split independent groups into separate diagrams or simplify edges, rebuild, and re-run `inspect`.

## Gotchas

- Zensical mounts Mermaid SVGs inside a closed Shadow DOM (`attachShadow({mode: "closed"})`). Normal DOM queries after page load cannot read `<svg>` metrics; `verify_site.py` injects a verification-only `attachShadow` hook before page scripts execute so metrics work reliably.
- Passing `uvx zensical build` only proves `<pre class="mermaid">` HTML was emitted. Syntax errors, extreme downscaling, awkward wrapping, and empty quadrants only appear after Mermaid v12 renders in a real browser.
- Connecting unrelated subgraphs with cross-section edges (such as `JARs`, `POMs`, or `daily checks` lines) causes Dagre to widen the entire `viewBox` and shrink text below 10px. Prefer separate focused diagrams per section over one giant unified graph.
- Zensical's repository badge queries `api.github.com/repos/<owner>/<repo>/releases/latest`, which returns HTTP 404 when the docs repository has no GitHub Releases. `verify_site.py` ignores only that specific optional 404 while failing on all local and Mermaid CDN request errors.
- When `inspect` fails on a readability check, never raise thresholds or disable checks to turn the run green.
