---
title: Glossary
description: Shared terms and stable anchor definitions for SciJava maintenance, Maven, and pombast.
---

# Glossary

Shared terminology across SciJava release engineering and ecosystem maintenance.

## Artifact

A versioned Maven package identified by `groupId:artifactId:version`, published as a `.jar` (or `.pom`) alongside `-sources.jar`, `-javadoc.jar`, `-tests.jar`, and checksums.

## Bill of Materials (BOM)

A parent POM (`org.scijava:pom-scijava`) that declares compatible `<dependencyManagement>` versions for ~620 ecosystem and third-party artifacts so downstream projects stay aligned. See [Parent POMs and the SciJava BOM](libraries/parent-poms.md).

## Managed version

A dependency version declared in `pom-scijava`'s `<dependencyManagement>` using a `<artifactId>.version` property so child POMs omit hardcoded versions and inherit verified compatibility.

## Melt

A `pombast melt` check that resolves all managed `pom-scijava` artifacts together into one synthetic classpath to catch duplicate classes and split packages. See [BOM validation with `pombast`](libraries/pombast.md).

## Parent POM

A Maven POM extended via `<parent>` to inherit shared build configuration (`pom-scijava-base`) and dependency version management (`pom-scijava`).

## Release

An immutable, tagged version (no `-SNAPSHOT` suffix) built and deployed by GitHub Actions (`ci-build.sh`) after running `release-version.sh`. See [Development and release lifecycle](libraries/lifecycle.md).

## SciJava component collection

The set of artifacts whose versions are managed by the `pom-scijava` BOM. Membership is concrete: an artifact is in the collection if `pom-scijava` declares its version. Members that are also part of the [SciJava software stack](#scijava-software-stack) receive automated compatibility testing with [`pombast`](libraries/pombast.md) and [hosted Javadoc](libraries/javadoc.md). Third-party members do not, since they may not follow SciJava practices (for example, they may build with Gradle instead of Maven). See [Parent POMs and the SciJava BOM](libraries/parent-poms.md).

## SciJava software stack

The layered software built on SciJava foundations and following SciJava development practices: the `scijava` and `imglib` foundations, the libraries and applications built on them (such as ImageJ2, SCIFIO, and Fiji), and downstream tools (such as TrackMate). See [Component architecture](libraries/architecture.md).

The stack and the [component collection](#scijava-component-collection) overlap but differ. A project can be part of the stack without being managed by the BOM, although SciJava-based projects are encouraged to join it, to gain [compatibility testing](libraries/pombast.md) and [hosted Javadoc](libraries/javadoc.md). Conversely, the BOM also manages third-party libraries that are not part of the stack.

## Smelt

A `pombast smelt` compatibility suite that checks out each managed component's released Git tag, injects the candidate BOM `<dependencyManagement>`, and runs both `binary-test` (bytecode compatibility) and `source-build` (compile and test compatibility). See [BOM validation with `pombast`](libraries/pombast.md).

## SNAPSHOT

A mutable development version (ending in `-SNAPSHOT`) allowed on topic branches and `main` before release, but forbidden as a dependency on `main` by `RequireReproducibleBuilds`.
