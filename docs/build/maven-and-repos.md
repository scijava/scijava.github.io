---
title: Maven Repositories and Deployment
description: How maven.scijava.org and Maven Central work, snapshot versus release rules, and Sonatype Central Publishing requirements.
---

# Maven repositories and deployment

SciJava artifacts publish to two Maven repositories: [Maven Central](https://central.sonatype.com/) (default for core libraries) and the self-hosted SciJava Nexus repository at [maven.scijava.org](https://maven.scijava.org/).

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
    Local["Local checkout"] -->|"mvn install"| M2["~/.m2/repository"]
    Local -->|"push or tag"| CI["GitHub Actions"]
    CI -->|"SNAPSHOT or SciJava"| SJ["maven.scijava.org (Nexus)"]
    CI -->|"Central release"| MC["Maven Central"]
```

## Local install, snapshot deploy, and release

| Action | Trigger | Destination | Mutability |
|---|---|---|---|
| Local install (`mvn install`) | Local developer build | `~/.m2/repository` | Local only, overwritten freely |
| Snapshot deploy (`mvn deploy`) | CI on `main` `SNAPSHOT` push | `maven.scijava.org` snapshots repo | Timestamped snapshots, not for releases |
| Release deploy (`mvn release:perform`) | CI on a release tag | Maven Central or `maven.scijava.org` releases repo | Immutable release artifact |

SciJava parent POMs select between Maven Central and `maven.scijava.org` through `<releaseProfiles>`. See [Parent POMs and the SciJava BOM](parent-poms.md#release-profiles) for profile configuration and [CI and release scripts](ci-and-releasing.md) for how GitHub Actions invokes these goals.

## Maven Central requirements

Publishing to Maven Central is stricter than `maven.scijava.org` and is gated per `groupId`.

- **Registered groupIds:** `org.scijava`, `net.imagej`, `net.imglib2`, `io.scif`, and `sc.fiji`. Core libraries deploy to Central; most `sc.fiji` plugins still deploy to `maven.scijava.org`, with bottom-up migration to Central as an ongoing goal.
- **Required artifacts:** Main `.jar`, `-sources.jar`, `-javadoc.jar`, `.pom`, checksums, and GPG `.asc` signatures.
- **Required POM metadata:** Name, description, URL, license, developers, and SCM block, enforced automatically by [`pom-scijava-base`](parent-poms.md).
- **Authentication:** Sonatype retired OSSRH Jira and migrated to Sonatype Central Publishing. CI deploys under the `scijava-ci` identity using generated opaque auth tokens and GPG signing keys; see [CI and release scripts](ci-and-releasing.md) for the required GitHub Actions secrets.

## `maven.scijava.org` hosting overview

`maven.scijava.org` runs Sonatype Nexus 3 Core behind Apache, hosted by LOCI. It stores SciJava releases, snapshots, and third-party artifacts not available on Maven Central, and exposes a unified `public` proxy group used by SciJava builds and `pombast`.

It also mirrors useful third-party repositories on demand. If an upstream repository goes offline, as several have over the years, old SciJava builds keep working because their dependencies come from the mirror.

> **Note:** Since December 2026, `maven.scijava.org` proxies Maven Central only for the groupIds relevant to the [SciJava component collection](../glossary.md#scijava-component-collection). A build that needs any other artifact from Central misses on `scijava.public` first, then fetches it from Central directly.

For repository URLs and low-level Maven settings, see [scijava/pom-scijava-base](https://github.com/scijava/pom-scijava-base) and [scijava/pom-scijava](https://github.com/scijava/pom-scijava).
