---
title: Parent POMs and the SciJava BOM
description: Roles, Enforcer rules, release profiles, and BOM version properties of pom-scijava-base and pom-scijava.
---

# Parent POMs and the SciJava BOM

SciJava splits shared Maven configuration into two parent POMs: [scijava/pom-scijava-base](https://github.com/scijava/pom-scijava-base) for build plugins and rules, and [scijava/pom-scijava](https://github.com/scijava/pom-scijava) for the ecosystem Bill of Materials (BOM).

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
    Base["pom-scijava-base (plugins & rules)"] -->|"parent POM"| BOM["pom-scijava (BOM, ~620 versions)"]
    BOM -->|"parent POM"| Comp["Component pom.xml"]
    Comp -->|"bundled dependency"| App["Applications (e.g., Fiji)"]
```

## `pom-scijava-base` compared with `pom-scijava`

| Parent POM | What it manages | Who should extend it |
|---|---|---|
| `org.scijava:pom-scijava-base` | Maven plugin versions, compiler and Javadoc defaults, Enforcer rules, release profiles, and `scijava-maven-plugin` goals. Zero dependency version management. | `pom-scijava` itself, or standalone base libraries that cannot depend on the BOM. |
| `org.scijava:pom-scijava` | Inherits everything from `pom-scijava-base` and adds `<dependencyManagement>` for ~620 ecosystem and third-party artifacts plus a Gradle version catalog (`scijava-gradle-catalog-and-platform`). | Standard SciJava, ImageJ2, ImgLib2, SCIFIO, and Fiji components. |

> **Note:** Never inherit from the obsolete `fiji/pom-fiji`. Use `org.scijava:pom-scijava` as the single source of truth.

## What `pom-scijava-base` configures and enforces

Verified against `pom-scijava-base:22.0.0`:

- **Build defaults:** `<defaultGoal>install</defaultGoal>`, `<scijava.jvm.version>11</scijava.jvm.version>`, `<scijava.mvn.version>3.6.3</scijava.mvn.version>`, UTF-8 encoding, automatic `-sources.jar` and `-tests.jar` generation, and JAR manifest entries (`Automatic-Module-Name`, `Implementation-Build`, `Implementation-Date`).
- **Javadoc config:** Allocates `1024m` max memory and configures a single JDK `<link>` (`${scijava.javadoc.url.java}`) to avoid rate-limiting and slow builds from hundreds of external links.
- **App population:** Binds `scijava-maven-plugin:populate-app` to `install`, activating when `-Dscijava.app.directory=/path/to/app` is passed.
- **Enforcer rules (`maven-enforcer-plugin`):**
    - `requireMavenVersion`, `requireJavaVersion`, and `requirePluginVersions`.
    - `banDuplicateClasses` (with `${allowedDuplicateClasses}` allowlist) to catch split packages and unshaded uber-JARs.
    - `enforceBytecodeVersion` ensuring no compile/runtime dependency requires a newer JDK than `${scijava.jvm.version}`.
    - `requireDeveloperRoles` and `requireContributorRoles` enforcing the seven valid SciJava [team roles](../team/roles.md).
    - `RequireElements` requiring core POM metadata (`name`, `description`, `url`, `inceptionYear`, `organization`, `licenses`, `developers`, `contributors`, `mailingLists`, `scm`, `issueManagement`, `ciManagement`, and license properties).
    - `RequireReproducibleBuilds` rejecting `SNAPSHOT` dependencies across core SciJava groupIds.

## Release profiles

The `<releaseProfiles>` property in a project's `pom.xml` selects which repository from [Maven repositories](maven-and-repos.md) receives artifacts during `mvn release:perform`. Both profiles live in `pom-scijava-base` (`22.0.0`):

- **`sonatype-oss-release` (default):** Publishes to Maven Central using `org.sonatype.central:central-publishing-maven-plugin` (`publishingServerId=central`, `autoPublish=true`, `waitUntil=published`), skips `maven-deploy-plugin`, signs artifacts with `maven-gpg-plugin`, and attaches `-javadoc.jar`.
- **`deploy-to-scijava`:** Publishes over WebDAV (`wagon-webdav-jackrabbit`) to `https://maven.scijava.org/content/repositories/releases` (`scijava.releases`) and `snapshots` (`scijava.snapshots`), and attaches `-javadoc.jar`.

To release to `maven.scijava.org` instead of Maven Central, set `<releaseProfiles>deploy-to-scijava</releaseProfiles>` in the project POM.

> **Note:** The legacy `deploy-to-imagej` profile is obsolete. Use `sonatype-oss-release` or `deploy-to-scijava`.

## Version properties and BOM implications

Inside `pom-scijava`, every managed artifact defines a version property named `<artifactId>.version` (or `<groupId>.<artifactId>.version` when artifactIds collide) referenced in `<dependencyManagement>`.

- **CLI overrides:** Developers can test against a candidate dependency version without editing XML by passing `-D<artifactId>.version=<ver>`.
- **Temporary pins:** If a component needs a newly released dependency before `pom-scijava` bumps it, override that single version property locally, then delete the pin when updating the `pom-scijava` parent version.
- **Platform profiles:** OS-specific artifacts (such as JavaFX) use Maven profile activation; `jgo` implements the same profile resolution and can emulate target OSes.
- **Java ceiling:** Keep BOM version bumps compatible with the current ecosystem ceiling (Java 21 in `pombast.toml` `[melt]`). Do not bump to Java 25-only releases yet.
- **Why join the BOM:** Managed SciJava-based components receive automated binary and source compatibility testing ([BOM validation with `pombast`](pombast.md)) and immutable hosted API docs ([Hosted Javadoc](javadoc.md)). Unmanaged artifacts can break silently when shared dependencies evolve.

For exhaustive property tables and empty-field override syntax, see the [scijava/pom-scijava-base](https://github.com/scijava/pom-scijava-base) and [scijava/pom-scijava](https://github.com/scijava/pom-scijava) repositories.
