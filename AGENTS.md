# Agent guide for scijava.github.io

Follow these repository rules whenever editing files in `scijava/scijava.github.io`.

## Purpose and audience

- `scijava.org` is the home of the SciJava layer: what SciJava is, its components, and how the team builds, releases, and maintains them. Write for newcomers, developers using the libraries, contributors, and maintainers alike.
- Policies and technical architecture here must hold across all or most of the SciJava software stack. Litmus test: is it more general than ImageJ? ImageJ- and Fiji-specific content belongs on `imagej.net`. ImageJ and Fiji may appear as examples, not as the subject.
- User guides and plugin-author tutorials for each SciJava-based application belong with that application (for ImageJ and Fiji, on `imagej.net`). Do not duplicate content across sites. Link to the canonical page instead.
- Pages about a tool say what it does, why it matters, and how to act on its output. How the tool works internally and how to run it belong in the tool's README.
- Exhaustive CLI flag tables, POM property lists, and API docs belong in their owning code repositories and Javadoc. Link to them instead of copying them here.
- Document current solutions. Mention previous ones only when they were widely known and used.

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

- Keep reference and workflow pages short and scannable (target roughly 80 to 150 lines per topic page).
- Introductory pages (Home, component overviews) may use more prose. Explain what something is and why it matters before how it works.
- Include one clean Mermaid diagram near the top of every architecture or workflow page. Prefer vertical (`flowchart TD`) layouts with short edge labels (1 to 3 words), consistent arrow direction (upstream artifact or source feeding downstream target), and concise single-line node names. Quote Mermaid node labels that contain parentheses, brackets, or punctuation.
- Add Mermaid `click` links on architecture map nodes pointing to their guide pages on this site (or external repositories when no guide page exists yet) instead of duplicating the map in a separate links table.
- Use short declarative sentences in active voice without filler, em dashes, or decorative emojis. Use "maintainer" consistently (avoid jargon such as "operator").
- When migrating or editing prose written by a person, preserve the author's voice, humor, and rationale. Change only what is wrong, outdated, or out of scope. This takes precedence over the style and length rules above. Keep the reasons behind a decision, since readers cannot recover them from the source code.
- Name exact public repositories, scripts, flags, and URLs. Mark in-progress or unshipped work clearly so docs do not claim automation that is not live yet.

## Security and privacy boundary

Never name private repositories or internal resources in this public repository, and never copy private operational data into it. Forbidden data includes private repository names, internal server or VM hostnames, IP addresses, hardware serial numbers, contact phone numbers, private spreadsheet URLs, Apache configs, `.htaccess` files, and credentials. Refer to private hosting procedures only in general terms and only when actually relevant and needed.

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

## End-to-end verification skill

Use the project-local verification skill at [`.agents/skills/verify-scijava-docs/`](.agents/skills/verify-scijava-docs/SKILL.md) (generated by `/create-verification-skill` from [uw-loci/agent-skills](https://github.com/uw-loci/agent-skills)) whenever adding or editing pages, Mermaid diagrams, Zensical configuration, or static passthrough scripts. It drives the built site in headless Chromium to check Mermaid diagram scale, whitespace balance, routing sprawl, clickable links, client-side search, theme toggles, and static passthrough routes, and captures light and dark PNG screenshots for visual inspection.

- `/develop` prefers `.agents/skills/verify-scijava-docs/` for end-to-end verification instead of relying on build exit codes alone.
- Run `/maintain-verification-skill` to audit and update `.agents/skills/verify-scijava-docs/` and its feature map as the documentation site grows.

