---
title: Development and Release Lifecycle
description: Five phases from topic branch to released artifact, BOM management, and consumer distribution.
---

# Development and release lifecycle

Every SciJava component moves through five distinct phases. Phases 1 through 4 belong to the SciJava build and Maven layer. Phase 5 hands released artifacts off to downstream consumers such as Maven users, Python bridges, Appose environments, and ImageJ update sites.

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
    P1["1. In development (topic branch)"] -->|"merge release-ready commits"| P2["2. On main (no SNAPSHOTs)"]
    P2 -->|"release-version.sh + CI"| P3["3. Released (Maven repo)"]
    P3 -->|"version bump PR"| P4["4. Managed (pom-scijava BOM)"]
    P4 -->|"consumer hand-off"| P5["5. Distributed (Fiji, jgo, Maven)"]
```

## Phase 1. In development (topic branch)

Work on a feature branch when changes depend on unreleased `SNAPSHOT` dependencies or need history cleanup before merge.

- Prefix commits that depend on `SNAPSHOT` versions or require rebasing before merge with `WIP:`.
- Do not use `WIP:` merely for small, self-contained, valid commits.
- Before opening a pull request or merging, verify every commit on the branch compiles and passes tests with [`check-branch.sh`](ci-and-releasing.md).

## Phase 2. On `main` (release-ready)

SciJava follows a release-early, release-often model where any maintainer can cut a release from `main` (or `master`) at any time.

- Every commit on `main` must compile, pass tests, and pin **release versions only**.
- The `RequireReproducibleBuilds` Enforcer rule in `pom-scijava-base` rejects `SNAPSHOT` dependencies for `org.scijava`, `net.imagej`, `net.imglib2`, `io.scif`, and `sc.fiji`.
- Lint-free Javadoc is not enforced on every commit, but it is enforced at release time. Check locally with `mvn clean install javadoc:javadoc > build.log` and inspect for `error:` lines.

## Phase 3. Released to Maven

Cutting a release tags an immutable commit and lets GitHub Actions build and publish the JAR, `-sources.jar`, `-javadoc.jar`, `-tests.jar`, `.pom`, and checksums.

- Run `release-version.sh` from a clean `main` checkout; see [CI and releasing](ci-and-releasing.md).
- Artifacts land on Maven Central (`sonatype-oss-release`) or `maven.scijava.org` (`deploy-to-scijava`); see [Maven repositories](maven-and-repos.md).

## Phase 4. Managed in `pom-scijava`

Bump the component's `<artifactId>.version` property in [scijava/pom-scijava](https://github.com/scijava/pom-scijava) via pull request (or direct push for trivial single bumps).

- `pombast` checks classpath alignment (`melt`) and compiles and tests managed dependents (`smelt`) against the new version.
- Unmanaged components do not receive automated BOM compatibility testing and can break silently on upstream changes.

## Phase 5. Distributed to consumers

Downstream consumers pull immutable release artifacts from Maven rather than unverified local builds.

- **Maven and Gradle projects** consume the released version or inherit it from `pom-scijava`.
- **Python and launcher tools** (`jgo`, `scyjava`, PyImageJ) resolve Maven coordinates directly.
- **ImageJ update sites** fetch CI-built release JARs from Maven before uploading:
  - Run `mvn dependency:get -Dartifact=<groupId>:<artifactId>:<version>` inside a repository whose POM declares `maven.scijava.org`.
  - Or run `jgo add <coords>` followed by `jgo sync` to populate `.jgo/jars` and `.jgo/modules`.
  - Or run `mvn -Dscijava.app.directory=/path/to/Fiji.app` to invoke the `populate-app` goal of `scijava-maven-plugin` during `install` (copies JARs into `jars/` and ImageJ1 plugins into `plugins/`).

> **JPMS gotcha with `jgo`:** `jgo` heuristically splits dependencies between `jars/` (classpath) and `modules/` (module path), which can break older non-modularized JARs. Pass `jgo --classpath-only` to force classpath loading.
