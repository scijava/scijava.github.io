# Contributing to scijava.org

This repository holds the SciJava website: an introduction to SciJava and its components, plus the team practices and build infrastructure behind them. Keep pages clear and durable, so newcomers can find their way in and maintainers can understand core systems in minutes.

## Audience and scope

- **Introduce SciJava and its components.** Explain what each part of the SciJava layer is for and how the parts fit together.
- **Document team practices and build infrastructure.** Cover architecture, versioning, release engineering, BOM validation, and high-level hosting concepts.
- **Keep content stack-wide.** Policies and technical architecture here must hold across all or most of the SciJava software stack. Ask: is it more general than ImageJ? ImageJ- and Fiji-specific content belongs on [imagej.net](https://imagej.net/).
- **Keep application guides with their applications.** For ImageJ and Fiji user guides and plugin-author tutorials, that is [imagej.net](https://imagej.net/). Do not copy prose across sites. Link to the canonical page instead.
- **Keep tool internals and exhaustive reference in code repositories.** Say what a tool does and how to act on its output. Link to repository READMEs, `--help` output, and Javadoc for how it works, flag lists, and POM tables.

## Security and privacy boundary

Never name private repositories or internal resources, and never commit private operational details into this public repository. That includes:

- Private repository names, internal server or VM hostnames, IP addresses, and hardware serial numbers
- Emergency contact phone numbers or private spreadsheets
- Apache virtual host configs, `.htaccess` files, and WebDAV credential stores
- Unreleased server administration scripts

Document only public architecture, protocols, and workflows here. State simply that server inventories, configurations, and credentials stay private.

## Portable CommonMark rule (no PyMdown-only syntax)

The site builds with Zensical, but all documentation must remain portable to any standard CommonMark static site generator. **Do not use PyMdown-only or MkDocs-only Markdown extensions.**

Both `zensical.toml` (parser configuration) and `scripts/check_markdown.py` (run in CI) enforce this rule.

| Avoid (non-portable) | Use instead (portable CommonMark) |
|---|---|
| `!!! note` / `??? note` admonitions | Standard blockquote: `> **Note:** ...` |
| `=== "Tab"` content tabs | Standard headings (`### Option A`) |
| `--8<-- "file.md"` snippet includes | Link directly to the source file |
| `{ .class }`, `{ #id }`, `{: ... }` attribute lists | Standard Markdown links and headings |
| `==highlight==`, `^^insert^^`, `++ctrl+c++` | `**bold**` and inline code `` `Ctrl+C` `` |
| `:rocket:` or `:material-check:` shortcodes | Plain text |
| `icon:` in YAML front matter | Standard `title` and `description` front matter only |

Standard GitHub Flavored Markdown tables, fenced code blocks, and fenced `mermaid` diagram blocks are allowed and encouraged.

## Writing style

- Write short, direct sentences in active voice.
- Open every architecture or workflow page with one simple Mermaid diagram. Prefer vertical (`flowchart TD`) layouts with concise single-line node labels, short edge labels, and clickable nodes (`click`) instead of duplicating diagrams as link tables.
- Avoid long narrative prose dumps. Prefer concise bullets, tables, and diagrams over multi-paragraph explanations. Introductory pages may use more prose where it helps a newcomer understand what something is and why it matters.
- State exact public repository names, script names, commands, and URLs.

## Local checks before opening a pull request

```bash
uv run python scripts/check_markdown.py docs
uvx zensical build --clean
uv run python scripts/stage_static.py
```
