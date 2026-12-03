# Agent guide for scijava.github.io

Follow these repository rules whenever editing files in `scijava/scijava.github.io`.

## Purpose and audience

- `scijava.org` is a succinct, diagram-first maintenance handbook for SciJava and UW-LOCI maintainers.
- Community user guides and plugin-author tutorials belong on `imagej.net`. Do not duplicate content across both sites.
- Exhaustive CLI flag tables, POM property lists, and API docs belong in their owning code repositories and Javadoc. Link to them instead of copying them here.

## Mandatory Markdown portability constraint

This site builds with **Zensical**, but content must stay portable to plain CommonMark so changing site generators later requires zero content rewrites.

- **Never use PyMdown-only or MkDocs-only syntax** in `docs/**/*.md`:
  - No `!!!` or `???` admonitions or collapsible blocks (use `> **Note:** ...` blockquotes instead).
  - No `===` content tabs (use standard headings).
  - No `--8<--` snippet includes.
  - No `attr_list` braces (`{ .class }`, `{ #id }`, `{: ... }`).
  - No `==mark==`, `^^insert^^`, `++keys++`, or `:emoji:` / `:icon:` shortcodes.
  - No Zensical-specific `icon:` keys in YAML front matter (keep front matter to `title` and `description`).
- **Do not enable PyMdown-only extensions in `zensical.toml`.** Keep `[project.markdown_extensions]` limited to `toc.permalink`, `pymdownx.highlight`, and `pymdownx.superfences` with only the `mermaid` custom fence.
- Allowed constructs: standard CommonMark, GFM tables, YAML front matter (`title`, `description`), fenced code blocks, and fenced `mermaid` blocks.

## Writing and diagram rules

- Keep pages short and scannable (target roughly 80 to 150 lines per topic page).
- Include one clean Mermaid diagram near the top of every architecture or workflow page. Prefer vertical (`flowchart TD`) layouts with short edge labels (1 to 3 words), consistent arrow direction (upstream artifact or source feeding downstream target), and concise single-line node names. Quote Mermaid node labels that contain parentheses, brackets, or punctuation.
- Add Mermaid `click` links on architecture map nodes pointing to their handbook guide pages (or external repositories when no guide page exists yet) instead of duplicating the map in a separate links table.
- Use short declarative sentences in active voice without filler, em dashes, or decorative emojis. Use "maintainer" consistently (avoid jargon such as "operator").
- Name exact public repositories, scripts, flags, and URLs. Mark in-progress or unshipped work clearly so docs do not claim automation that is not live yet.

## Security and privacy boundary

Never name private repositories or internal resources in this public repository, and never copy private operational data into it. Forbidden data includes private repository names, internal server or VM hostnames, IP addresses, hardware serial numbers, contact phone numbers, private spreadsheet URLs, Apache configs, `.htaccess` files, and credentials. Refer to private hosting procedures only in general terms (for example, "Server inventories, configurations, and credentials stay private.").

## Static passthrough directories

The `scripts/stage_static.py` script provides support for static directories via its `STATIC_DIRS` list. Currently that list is empty, but it is available for future expansion of any future desired non-Zensical static content.

## Required verification before committing

Run all three commands locally and confirm zero errors:

```bash
uv run python scripts/check_markdown.py docs
uvx zensical build --clean
uv run python scripts/stage_static.py
```

When adding or editing pages, also verify the local build output (`site/`) contains the expected HTML pages, `<pre class="mermaid">` blocks, `site/search.json`, and `site/CNAME`.
