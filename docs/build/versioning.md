---
title: Versioning
description: How SciJava components apply Semantic Versioning, what counts as public API, and how versions propagate through the BOM.
---

# Versioning

Every SciJava component is versioned independently using [Semantic Versioning](https://semver.org/) (SemVer). A version number tells downstream developers whether an upgrade is safe for their code.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 36
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    Change["Change since last release"] -->|"breaks public API"| Major["MAJOR bump"]
    Change -->|"adds public API"| Minor["MINOR bump"]
    Change -->|"fixes only"| Patch["PATCH bump"]
```

`release-version.sh` checks that each release is a valid bump from the previous one. See [CI and release scripts](ci-and-releasing.md).

## Maturity levels

| Version form | Meaning |
|---|---|
| `0.M.n` | Incubating. The API may change. We deprecate before removing where we can, but downstream code may break. |
| `M.n.p-beta-a` | API still under development. "Beta" does not mean feature complete. Less volatile than `0.x`. |
| `M.n.p-rc-a` | Release candidate. Close to a mature release. |
| `M.n.p` (`M` at least 1) | Mature. Committed to backward compatibility for as long as possible. Even major bumps make only the breaking changes they need. |

A major bump does not mean a shiny new version with lots of features. It more likely means deprecated API was removed or moved. A minor bump can mean one new method or many new features. SemVer speaks to compatibility, not significance.

## What counts as public API

SemVer covers changes to public API. Each project must define what that is. For SciJava it means the following.

**Covered by the version number:**

- **API**: the classes, methods, and interfaces that downstream code *calls*. If your code calls `ModuleService.getModules()` from `scijava-common`, that method keeps a compatible signature until the major version increases.
- **Intended behavior**: the documented contract of a method. If the meaning of `Context.isStrict()` changes, that is a major bump even though the signature did not change. Implementing a method that previously threw `UnsupportedOperationException` only needs a minor bump, because it moves toward the intended behavior.

**Not covered by the version number:**

- **Unintended behavior**: fixing a bug is a patch, even if downstream code relied on the bug.
- **SPI** (service provider interface): the types that downstream code *extends or implements*. Adding a method to an interface breaks implementors, but is still a minor bump.
- **Dependencies**: see [Is SemVer transitive?](#is-semver-transitive).

### Shielding implementors from SPI changes

SciJava interfaces usually come with an abstract base class or default implementation. Extend it instead of implementing the interface directly, and new interface methods will not break your code.

| Interface | Base class to extend |
|---|---|
| `org.scijava.plugin.RichPlugin` | `org.scijava.plugin.AbstractRichPlugin` |
| `org.scijava.command.Command` | `org.scijava.command.ContextCommand` |
| `org.scijava.service.Service` | `org.scijava.service.AbstractService` |
| `org.scijava.module.ModuleService` | `org.scijava.module.DefaultModuleService` |

Maintainers should do their part too: limit SPI breakage where possible, and prefer fixing upstream over working around upstream bugs downstream.

## Is SemVer transitive?

SemVer is clear within one project. What to do when dependencies change is not. SciJava's convention depends on the kind of project.

**Standard projects** (libraries and applications): **no**. Adding, dropping, or upgrading a dependency changes the project's version only if the project's own public API changes too. A downstream Maven project sees the new release as backward compatible. Dependency convergence is a separate concern, handled by the [BOM](parent-poms.md), not by version numbers.

**Bill of Materials projects** (`pom-scijava`): **yes**. A BOM's public API is the union of everything it manages. Its next release takes the most significant bump among its managed components.

> **Example:** `pom-scijava` is at `5.4.3`. It updates component X from `1.0.3` to `1.1.0` (minor) and component Y from `2.4.1` to `3.0.0` (major). The next `pom-scijava` release is `6.0.0`.

## Testing compatibility beyond SemVer

Version numbers cannot catch every incompatibility. [`pombast smelt`](pombast.md) builds and tests every managed component against a candidate BOM, checking binary and source compatibility across the whole stack.
