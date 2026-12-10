# scijava.org

Source repository for [scijava.org](https://scijava.org/), the maintainer documentation site for the SciJava software ecosystem.

Built with [Zensical](https://zensical.org/) from plain CommonMark files in `docs/` and deployed to GitHub Pages via GitHub Actions.

## Local preview and verification

Install [uv](https://docs.astral.sh/uv/), then run:

```bash
bin/go.sh
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before writing or editing pages. Coding agents must also follow [AGENTS.md](AGENTS.md).

## Repository layout

- `docs/`: Markdown source pages and site assets.
- `zensical.toml`: Site navigation, theme, and minimal portable Markdown extension config.
- `scripts/check_markdown.py`: CI check rejecting non-portable PyMdown and MkDocs syntax.
- `scripts/stage_static.py`: Copies `CNAME`, `favicon.png`, and unlinked legacy archives (`roi-model/`, `scijava-common/`) into `site/` without indexing them into navigation or search.
- `.github/workflows/docs.yml`: PR verification and GitHub Pages deployment workflow.
