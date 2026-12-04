---
title: ImageJ Wiki (imagej.net)
description: How imagej/imagej.github.io builds with Jekyll, enforces CI checks, grants Outside Collaborator access, and populates POM sidebars.
---

# ImageJ wiki (`imagej.net`)

[imagej.net](https://imagej.net/) is the community-facing wiki for ImageJ, Fiji, and related bioimage tools, built from [imagej/imagej.github.io](https://github.com/imagej/imagej.github.io). It replaced earlier server-side PHP stacks (MediaWiki and Drupal) to reduce security exposure and hosting maintenance.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 34
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    PR["Contributor PR"] -->|"build.yml"| CI["`Jekyll build +
run-all-checks.sh`"]
    CI -->|"merge to main"| Pages["GitHub Pages (imagej.net)"]
    Maven["`maven.scijava.org
(released POMs)`"] -->|"client-side JS"| Pages
    Search["`search.image.sc
(Typesense)`"] -->|"InstantSearch.js"| Pages
```

## Build stack and CI checks

- **Generator:** GitHub Pages with Jekyll, Liquid templates, kramdown, Rouge syntax highlighting, and Typesense plus InstantSearch.js for search.
- **CI workflow (`.github/workflows/build.yml`):** Runs on `push` and `pull_request` to `main` using Ruby 4.0 and Node 24, builds via `bundle exec jekyll build`, and runs `_bin/run-all-checks.sh`:
    - `check-page-generation.sh`
    - `check-user-ids.sh`
    - `check-include-usage.sh` and `check-include-help.sh`
    - `check-html-ids.sh`
    - `check-accessibility.sh`
- **Trade-offs:** Static rebuilds take roughly 2 to 10 minutes after merge, and editing uses GitHub Markdown rather than a WYSIWYG editor.

## Trusted-editor governance

`imagej/imagej.github.io` uses the same low-friction collaborator model as `imagej/list-of-update-sites`:

1. New editors open a pull request. CI catches broken Liquid syntax, invalid IDs, and accessibility issues before merge.
2. After a maintainer reviews and merges a legitimate first PR, they invite the contributor as an **Outside Collaborator** with write access scoped only to `imagej/imagej.github.io` (not the `imagej` organization).
3. Git history and local clones provide fast rollback if an accidental edit lands directly on `main`.

## Runtime POM metadata sidebars

Plugin and library pages on `imagej.net` avoid hand-maintained maintainer tables by declaring `artifact: <groupId>:<artifactId>` in page front matter.

- On page load, client-side JavaScript fetches the **latest released POM** from the Maven repository to populate the Vital Statistics and Team sidebar.
- **Gotcha:** Editing `<developers>` or `<contributors>` on GitHub `main` does **not** update `imagej.net` until a new Maven release is published.
- **Known tech debt:** The sidebar template JavaScript still references legacy Nexus 2 search URL syntax and needs updating to current repository search URLs.

For community editing guides and Liquid include conventions, see [imagej.net/editing](https://imagej.net/editing).
