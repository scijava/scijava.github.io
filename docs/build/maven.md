---
title: Maven
description: Why SciJava builds with Apache Maven, the minimal project layout and POM, and how to find and add dependencies.
---

# Maven

Every SciJava component builds with [Apache Maven](https://maven.apache.org/), a build tool that favors [convention over configuration](https://en.wikipedia.org/wiki/Convention_over_configuration). If Maven is new to you, read [What is Maven?](https://maven.apache.org/what-is-maven.html) and [Maven in 5 Minutes](https://maven.apache.org/guides/getting-started/maven-in-five-minutes.html) first.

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
    Parent["pom-scijava"] -->|"parent POM"| POM["Your pom.xml"]
    Repos["Maven repositories"] -->|"dependencies"| Build["mvn"]
    POM -->|"configures"| Build
    Src["src/main/java"] -->|"compiled by"| Build
    Build -->|"produces"| Jar["target/*.jar"]

    click Parent "../parent-poms/" "Parent POMs and the SciJava BOM"
    click Repos "../maven-and-repos/" "Maven repositories and deployment"
```

## Why Maven

- **Packaging:** Maven turns source code into JAR files with one command, `mvn`.
- **Dependencies:** A project declares what it needs, and Maven downloads it, instead of anyone tracking JAR files by hand.
- **Shared conventions:** Every component has the same layout and build steps, so a developer who knows one knows them all. Every major IDE opens Maven projects directly.
- **Reproducibility:** Release versions are immutable and development versions are marked `SNAPSHOT`. See [Reproducible builds](reproducible-builds.md).

## Project layout

A Maven project is a `pom.xml` plus a standard directory structure:

```text
pom.xml
src/main/java/        production code
src/main/resources/   other files packaged into the JAR
src/test/java/        unit tests
src/test/resources/   files used only by tests
```

Maven can override this layout, but do not. Breaking the convention only costs time.

## The POM

A SciJava-based project inherits from the [`pom-scijava` parent POM](parent-poms.md) and declares dependencies without versions, since the BOM manages them:

```xml
<parent>
  <groupId>org.scijava</groupId>
  <artifactId>pom-scijava</artifactId>
  <version><!-- latest release --></version>
  <relativePath />
</parent>

<groupId>org.example</groupId>
<artifactId>my-library</artifactId>
<version>0.1.0-SNAPSHOT</version>

<dependencies>
  <dependency>
    <groupId>org.scijava</groupId>
    <artifactId>scijava-common</artifactId>
  </dependency>
</dependencies>

<repositories>
  <repository>
    <id>scijava.public</id>
    <url>https://maven.scijava.org/content/groups/public</url>
  </repository>
</repositories>
```

The `groupId`, `artifactId`, and `version` (together, the *GAV*) identify an artifact. By convention, the `groupId` is a reversed domain name. The `scijava.public` repository is needed only for dependencies that are not on Maven Central. See [Maven repositories](maven-and-repos.md).

Rather than writing a POM from scratch, copy one from an existing component and edit it. `pom-scijava-base` requires full project metadata, and its error messages say what is missing.

## Finding a dependency

Search [maven.scijava.org](https://maven.scijava.org/) for a library name to find its GAV. It covers SciJava artifacts, mirrored third-party repositories, and the parts of Maven Central that the [SciJava component collection](../glossary.md#scijava-component-collection) uses. Search [central.sonatype.com](https://central.sonatype.com/) for anything else on Maven Central.

## Libraries outside the public repositories

If a library you need is in neither Maven Central nor `maven.scijava.org`:

1. Check whether the library's project publishes its own Maven repository, and add it under `<repositories>`.
2. Otherwise, ask on the [forum](https://forum.image.sc/) or in [developer chat](https://imagesc.zulipchat.com/) for the library to be added to `maven.scijava.org`. Make sure its license lets you redistribute it.

For local experiments only, `mvn install:install-file` installs a JAR into your local repository cache:

```shell
mvn install:install-file -Dfile=foo.jar -DgroupId=org.foo -DartifactId=foo -Dversion=1.0.0 -Dpackaging=jar
```

Nobody else can build your project from such a dependency, so do not publish code that relies on it. For an unversioned library, use a datestamp such as `20260920` as the version.

## Further reading

- [Maven's Getting Started guide](https://maven.apache.org/guides/getting-started/).
- [Maven: The Complete Reference](https://books.sonatype.com/mvnref-book/reference/index.html).
- [Multi-module releases](multi-module.md), for repositories with more than one component.
