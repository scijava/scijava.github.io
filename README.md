# scijava.org

Source repository for [scijava.org](https://scijava.org/), the maintainer documentation site for the SciJava software ecosystem.

Built with [Zensical](https://zensical.org/) from plain CommonMark files in `docs/` and deployed to GitHub Pages via GitHub Actions.

## Local preview and verification

Install [uv](https://docs.astral.sh/uv/) (or use Python 3 with `pip install zensical`), then run:

```bash
# Live local preview of docs/
uvx zensical serve

# Check Markdown portability (forbids PyMdown-only syntax)
uv run python scripts/check_markdown.py docs

# Full production build including static passthrough archives
uvx zensical build --clean
uv run python scripts/stage_static.py
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before writing or editing pages. Coding agents must also follow [AGENTS.md](AGENTS.md).

## Repository layout

- `docs/`: Markdown source pages and site assets.
- `zensical.toml`: Site navigation, theme, and minimal portable Markdown extension config.
- `scripts/check_markdown.py`: CI check rejecting non-portable PyMdown and MkDocs syntax.
- `scripts/stage_static.py`: Copies `CNAME`, `favicon.png`, and unlinked legacy archives (`roi-model/`, `scijava-common/`) into `site/` without indexing them into navigation or search.
- `.github/workflows/docs.yml`: PR verification and GitHub Pages deployment workflow.
