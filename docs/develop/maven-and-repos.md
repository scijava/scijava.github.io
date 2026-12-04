---
title: Maven Repositories and Deployment
description: How maven.scijava.org and Maven Central work, release profiles, and Sonatype Central Publishing requirements.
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
    Local -->|"push or tag"| CI["GitHub Actions (ci-build.sh)"]
    CI -->|"`SNAPSHOT
deploy-to-scijava`"| SJ["maven.scijava.org (Nexus)"]
    CI -->|"sonatype-oss-release"| MC["Maven Central"]
```

## Local install, snapshot deploy, and release

| Action | Trigger | Destination | Mutability |
|---|---|---|---|
| `mvn install` | Local developer run | `~/.m2/repository` | Local only, overwritten freely |
| `mvn -Pdeploy-to-scijava deploy` | `ci-build.sh` on `main` `SNAPSHOT` push | `maven.scijava.org` snapshots repo | Timestamped snapshots, not for releases |
| `mvn release:perform` | `ci-build.sh` on tag pushed by `release-version.sh` | Maven Central or `maven.scijava.org` releases repo | Immutable release artifact |

## Release profiles in `pom-scijava-base`

The `<releaseProfiles>` property in a project's `pom.xml` controls where `mvn release:perform` publishes artifacts. Both profiles live in [scijava/pom-scijava-base](https://github.com/scijava/pom-scijava-base) (verified against `22.0.0`):

- **`sonatype-oss-release` (default):** Publishes to Maven Central using `org.sonatype.central:central-publishing-maven-plugin` (`publishingServerId=central`, `autoPublish=true`, `waitUntil=published`), skips `maven-deploy-plugin`, signs artifacts with `maven-gpg-plugin`, and attaches `-javadoc.jar`.
- **`deploy-to-scijava`:** Publishes over WebDAV (`wagon-webdav-jackrabbit`) to `https://maven.scijava.org/content/repositories/releases` (`scijava.releases`) and `snapshots` (`scijava.snapshots`), and attaches `-javadoc.jar`.

To override the default and release to `maven.scijava.org` instead of Maven Central, set `<releaseProfiles>deploy-to-scijava</releaseProfiles>` in the project POM.

## Maven Central requirements

Publishing to Maven Central is stricter than `maven.scijava.org` and is gated per `groupId`.

- **Registered groupIds:** `org.scijava`, `net.imagej`, `net.imglib2`, `io.scif`, and `sc.fiji`. Core libraries deploy to Central; most `sc.fiji` plugins still deploy to `maven.scijava.org`, with bottom-up migration to Central as an ongoing goal.
- **Required artifacts:** Main `.jar`, `-sources.jar`, `-javadoc.jar`, `.pom`, checksums, and GPG `.asc` signatures (`maven-gpg-plugin`).
- **Required POM metadata:** Name, description, URL, license, developers, and SCM block (enforced automatically by `RequireElements` in `pom-scijava-base`).
- **Authentication:** Sonatype retired OSSRH Jira and migrated to Sonatype Central Publishing. CI uses generated opaque auth tokens (`CENTRAL_USER` and `CENTRAL_PASS`) plus GPG signing secrets (`SIGNING_ASC`, `GPG_KEY_NAME`, `GPG_PASSPHRASE`) under the `scijava-ci` deploy identity.

> **Note:** Old OSSRH secrets (`OSSRH_USER` and `OSSRH_PASS`) and the legacy `deploy-to-imagej` profile are obsolete. `ci-build.sh` warns if legacy OSSRH variables are set.

## `maven.scijava.org` hosting overview

`maven.scijava.org` runs Sonatype Nexus behind Apache, hosted by UW-LOCI. It stores SciJava releases, snapshots, and third-party artifacts not available on Maven Central, and exposes a unified `public` proxy group used by SciJava builds and `pombast`. Server inventories, configurations, and credentials stay private.

For full Maven configuration details and repository URLs, see [scijava/pom-scijava-base](https://github.com/scijava/pom-scijava-base) and [scijava/pom-scijava](https://github.com/scijava/pom-scijava).
