---
title: BOM Validation with pombast
description: What pombast checks about pom-scijava, when it runs, and how maintainers act on status.scijava.org.
---

# BOM validation with `pombast`

The [SciJava Bill of Materials](parent-poms.md) claims that hundreds of component versions work together. [pombast](https://github.com/scijava/pombast) tests that claim and generates the dashboards at [status.scijava.org](https://status.scijava.org/).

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
    BOM["pom-scijava + pombast.toml"] -->|"bin/check.sh"| Melt["`pombast melt
(duplicate classes)`"]
    BOM -->|"bin/check.sh"| Smelt["`pombast smelt
(binary + source)`"]
    Smelt -->|"smelt.json"| Status["status.scijava.org"]
    BOM -->|"bin/report.sh"| Report["status, badges, team"]
    Report -->|"HTML + JSON"| Status
```

This page covers what `pombast` checks and how to act on its results. For how it works and how to run it, see the [pombast README](https://github.com/scijava/pombast#readme).

## What `pombast melt` catches

`pombast melt` puts every managed component on one classpath and rejects **duplicate classes** and **snapshot dependencies**. Duplicate classes, from split packages or unshaded uber-JARs, cause failures such as `NoSuchMethodError` that depend on classpath order, and they break the Java module system. Unavoidable third-party overlaps are allowlisted, with a comment explaining each, in `pom-scijava`.

## What `pombast smelt` catches

`pombast smelt` checks out the released tag of each managed component selected in `pombast.toml` (those that follow SciJava practices), forces the candidate BOM's versions onto it, and runs two checks:

- **Binary compatibility:** runs the component's tests against its *released* classes. This catches runtime breakage, such as `NoSuchMethodError`, that a downstream user would hit without recompiling.
- **Source compatibility:** rebuilds the component from source and runs its tests. This catches compile-time breakage, such as ambiguous overloads.

Exceptions, such as tests that need hardware unavailable on CI or are known to be flaky, live in `pom-scijava`'s [`pombast.toml`](https://github.com/scijava/pom-scijava/blob/master/pombast.toml), each with a comment explaining why.

## When it runs

GitHub Actions workflows in [`scijava/pom-scijava`](https://github.com/scijava/pom-scijava) run `pombast`:

- **`build.yml`** runs `melt` and `smelt` on pushes to `master`, on pull requests, and weekly. On `master`, it publishes the `smelt` results to status.scijava.org.
- **`status.yml`** runs daily, and after each `master` build. It regenerates the status table, CI badges, and Team tab.

So when a pull request bumps a component version in the BOM, every component affected by the bump is rebuilt and tested before the pull request merges.

## Triage on `status.scijava.org`

The [status table](https://status.scijava.org/) shows, for each managed component, what the BOM manages, what is released, and what a maintainer should do next:

- **Cut:** the component has unreleased changes on its main branch. A [maintainer](../team/roles.md) should cut a release.
- **Bump:** a newer release exists than the BOM manages. Update `pom-scijava`, and `smelt` will test the change.
- **Vetting:** if the unreleased changes are not worth a release, or a component is pinned to an older version on purpose, record a `last-vetted` timestamp for it in `pombast.toml`. The component stops asking for action until it changes again.

The [Team tab](https://status.scijava.org/team) groups the same information by person, using the [roles](../team/roles.md) each component declares.
