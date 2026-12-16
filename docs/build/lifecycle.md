---
title: Development and Release Lifecycle
description: End-to-end five-phase workflow from topic branch to Maven release, BOM management, and consumer distribution.
---

# Development and release lifecycle

Every SciJava component moves through five phases that tie together [Maven repositories](maven-and-repos.md), [Parent POMs](parent-poms.md), and [CI release scripts](ci-and-releasing.md). Phases 1 through 4 belong to the build and Maven layer. Phase 5 hands released artifacts off to downstream consumers.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 30
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    P1["1. In development (topic branch)"] -->|"merge to main"| P2["2. On main (no SNAPSHOTs)"]
    P2 -->|"release-version.sh + CI"| P3["3. Released (Maven repo)"]
    P3 -->|"version bump PR"| P4["4. Managed (pom-scijava BOM)"]
    P4 -->|"consumer hand-off"| P5["5. Distributed (Maven, jgo, apps)"]
```

## Phase 1. In development (topic branch)

Work on a feature branch when changes depend on unreleased `SNAPSHOT` dependencies or need history cleanup before merge.

- See [`main` or a topic branch?](../team/working-together.md#main-or-a-topic-branch) for when a branch is worth it.
- Prefix commits that depend on `SNAPSHOT` versions or require rebasing before merge with `WIP:`.
- Do not use `WIP:` merely for small, self-contained, valid commits.
- Before opening a pull request or merging, verify every commit on the branch compiles and passes tests with [`check-branch.sh`](ci-and-releasing.md).

## Phase 2. On `main` (release-ready)

SciJava follows a release-early, release-often model where any maintainer can cut a release from `main` (or `master`) at any time.

- Every commit on `main` must compile, pass tests, and pin **release versions only**. `RequireReproducibleBuilds` in [`pom-scijava-base`](parent-poms.md) rejects `SNAPSHOT` dependencies across core SciJava groupIds.
- Lint-free Javadoc is enforced at release time rather than on every commit. Check locally with `mvn clean install javadoc:javadoc > build.log` and inspect for `error:` lines.

## Phase 3. Released to Maven

Run `release-version.sh` from a clean `main` checkout to tag an immutable commit and hand deployment off to GitHub Actions; see [CI and release scripts](ci-and-releasing.md). CI builds and publishes the release artifacts to Maven Central or `maven.scijava.org` according to `<releaseProfiles>` in [Parent POMs and BOM](parent-poms.md#release-profiles).

Repositories with several individually versioned modules release each module separately; see [Multi-module releases](multi-module.md).

## Phase 4. Managed in `pom-scijava`

Bump the component's `<artifactId>.version` property in [scijava/pom-scijava](https://github.com/scijava/pom-scijava) via pull request (or direct push for trivial single bumps).

- [BOM validation with `pombast`](pombast.md) checks classpath alignment (`melt`) and compiles and tests managed dependents (`smelt`) against the new version.
- Released `pom-scijava` versions also drive immutable API docs on [Hosted Javadoc](javadoc.md).
- Unmanaged components do not receive automated BOM compatibility testing and can break silently on upstream changes.

## Phase 5. Distributed to consumers

Downstream consumers pull immutable release artifacts from Maven rather than unverified local builds.

- **Maven and Gradle projects** consume the released version or inherit it from `pom-scijava`.
- **Python and launcher tools** (`jgo`, `scyjava`, PyImageJ) resolve Maven coordinates directly.
- **Application distributions** assemble CI-built release JARs from Maven rather than from local builds:
    - Run `mvn dependency:get -Dartifact=<groupId>:<artifactId>:<version>` inside a repository whose POM declares `maven.scijava.org`.
    - Or run `jgo add <coords>` followed by `jgo sync` to populate `.jgo/jars` and `.jgo/modules`.
    - Or run `mvn -Dscijava.app.directory=/path/to/app` to invoke the `populate-app` goal of `scijava-maven-plugin` during `install`, copying the component and its dependencies into the application directory.

> **JPMS gotcha with `jgo`:** `jgo` heuristically splits dependencies between `jars/` (classpath) and `modules/` (module path), which can break older non-modularized JARs. Pass `jgo --classpath-only` to force classpath loading.

> **See also:** Fiji builds a further distribution layer on top of these Maven releases: [update sites](https://imagej.net/update-sites/), delivered by the Fiji Updater. Maintainers of that layer should read [Update Site Infrastructure](https://imagej.net/update-sites/infrastructure).
