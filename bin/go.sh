#!/bin/sh

# Live local preview of docs/
uvx zensical serve

# Check Markdown portability (forbids PyMdown-only syntax)
uv run python scripts/check_markdown.py docs

# Full production build including static passthrough archives
uvx zensical build --clean
uv run python scripts/stage_static.py
