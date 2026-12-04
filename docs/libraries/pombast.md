---
title: BOM Validation with pombast
description: How pombast verifies pom-scijava via melt and smelt, drives status.scijava.org, and aggregates POM team roles.
---

# BOM validation with `pombast`

A Bill of Materials claims that ~620 component versions work together. [scijava/pombast](https://github.com/scijava/pombast) (Python, built on `jgo`, installed via `uv tool install`) tests that claim and generates the dashboards at [status.scijava.org](https://status.scijava.org/). It replaces the legacy `melting-pot` and `megamelt` shell scripts.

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

## `pombast melt` (classpath alignment)

`pombast melt` builds a synthetic project depending on all managed `pom-scijava` components at Java 21 (`[melt]` in `pombast.toml`).

- Verifies dependency alignment and rejects duplicate classes (split packages or unshaded vendored uber-JARs that cause non-deterministic `NoSuchMethodError` failures and break JPMS).
- Unavoidable third-party overlaps (such as `jruby-core` and `jnr-ffi`) are allowlisted with explanatory comments in `pom-scijava/pom.xml` and `pombast.toml`.

## `pombast smelt` (binary and source compatibility)

`pombast smelt` tests ~255 filtered components (`includes` and `excludes` globs in `pombast.toml`) against the candidate BOM:

1. Reads each component's `<scm>` URL and release `<tag>` from its published Maven POM and checks out that tag under `target/pombast/`.
2. Uses `jgo` (`java-info`) to select the required JDK version for each component.
3. Rewrites each checkout's `pom.xml` by hardcoding direct dependency versions and injecting the candidate BOM's `<dependencyManagement>` block, leaving `<parent>` intact so projects that do not extend `pom-scijava` still test cleanly.
4. Runs two checks per component, saving logs under `target/pombast/`:
    - **`binary-test`:** Unpacks the released JAR into `target/classes`, compiles and runs unit tests against BOM versions, and catches runtime bytecode breakages (`NoSuchMethodError`, `NoSuchFieldError`).
    - **`source-build`:** Cleans `target/`, recompiles main and test sources from scratch against BOM versions, and runs tests to catch compile-time breakages (such as overload ambiguity).

Per-component overrides live in `pombast.toml` with comments: `skip-tests` for hardware-only suites unavailable on CI (such as OpenCL tests) and `[remove-tests]` for slow remote or known flaky tests. Local runs may still fail on native system dependencies (such as `libblosc1` for `n5-blosc`) that CI installs in `.github/setup-build.sh`.

> **Open verification note:** Whether `pombast smelt` pins *unmanaged* transitive dependency versions resolved during `melt` is still under verification by maintainers.

## CI workflows and `status.scijava.org` triage

Three GitHub Actions workflows in `scijava/pom-scijava` drive verification and publishing:

- **`build.yml`** (push to `master`, PRs, and weekly Sunday schedule): Runs `ci-build.sh` and `bin/check.sh` (`melt` and `smelt`), and on `master` pushes publishes `target/pombast/smelt.json` to `scijava/status.scijava.org` `gh-pages`.
- **`status.yml`** (daily at 05:00 UTC and after `build` completes on `master`): Runs `bin/report.sh` (`pombast status`, `pombast badges`, `pombast team`) and publishes `index.html`, `badges.json`, `team.html`, and `team.json` to `status.scijava.org`.
- **`release.yml`** (version tags): Runs `ci-build.sh` to publish `pom-scijava` releases.

Key triage features on `status.scijava.org`:

- **`Should` column:** Flags `cut` (unreleased commits on `main`) and `bump` (newer Maven release available within the Java 21 BOM ceiling).
- **Vetting (`last-vetted`):** Timestamps in `pombast.toml` suppress noise for intentionally pinned major lines or non-functional commits. Stale `last-vetted` entries render in red bold italic so maintainers can prune them.
- **Authenticated badges (`pombast badges`):** Queries the GitHub API with authentication and encodes sort keys (`1` passing, `2` failing, `3` none). Repositories still using legacy split workflows (`build-main.yml`/`build-pr.yml`) need migration to unified `build.yml` or an override in `pombast.toml`.

## `pombast team` and POM `<role>` semantics

`pombast team` reads `<developers>` and `<contributors>` `<role>` tags from released Maven POMs (validated by [`pom-scijava-base`](parent-poms.md) Enforcer rules) and maps open GitHub issues and PRs onto the Team tab on `status.scijava.org`. Roles describe best-effort responsibilities without strict SLAs:

| POM `<role>` | Responsibility | Dashboard metric |
|---|---|---|
| `founder`, `contributor` | Recognition only | None |
| `developer` | New features | `enhancement` issues |
| `debugger` | Bug fixes | `bug` issues |
| `reviewer` | Pull request reviews | Open PRs |
| `support` | Community forum and GitHub triage | Open issues |
| `maintainer` | Merging PRs and cutting releases | Open PRs and pending releases |
| `lead` | Release schedule and scope decisions | None |

For CLI options and configuration keys, see [scijava/pombast](https://github.com/scijava/pombast) and [scijava/pom-scijava/pombast.toml](https://github.com/scijava/pom-scijava/blob/master/pombast.toml).
