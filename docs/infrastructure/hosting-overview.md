---
title: Hosting Overview
description: High-level split between GitHub Pages sites, LOCI-hosted web services, and public endpoint monitoring.
---

# Hosting overview

SciJava web services split across two hosting models: static sites deployed through **GitHub Pages**, and stateful or high-storage services hosted by **LOCI at the University of Wisconsin-Madison**.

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
    GH["GitHub Pages (static)"] -->|"serves"| Static["scijava.org, status.scijava.org"]
    LOCI["LOCI hosting (Apache, Nexus)"] -->|"serves"| Dynamic["maven.scijava.org, javadoc.scijava.org"]
    Static -->|"daily cram tests"| Tests["uw-loci/website-tests"]
    Dynamic -->|"daily cram tests"| Tests
```

## Service ownership summary

| Service | Backing technology | Hosting model | Maintenance guide |
|---|---|---|---|
| [scijava.org](https://scijava.org/) | Zensical (`scijava/scijava.github.io`) | GitHub Pages | This repository |
| [status.scijava.org](https://status.scijava.org/) | `pombast` HTML and JSON (`scijava/pom-scijava` CI) | GitHub Pages | [BOM validation (pombast)](../libraries/pombast.md) |
| [maven.scijava.org](https://maven.scijava.org/) | Sonatype Nexus behind Apache | LOCI | [Maven repositories](../libraries/maven-and-repos.md) |
| [javadoc.scijava.org](https://javadoc.scijava.org/) | Versioned HTML built by `pombast javadoc` | LOCI | [Hosted Javadoc](../libraries/javadoc.md) |

## Public endpoint monitoring

[uw-loci/website-tests](https://github.com/uw-loci/website-tests) runs daily GitHub Actions cram tests against public endpoints, redirects, and APIs across the services above so maintainers catch outages or broken redirects without needing shell access.

> **See also:** ImageJ-specific services use the same two hosting models: `imagej.net` on GitHub Pages, and `sites.imagej.net` and the wiki's search backend at LOCI. See [Wiki Infrastructure](https://imagej.net/editing/infrastructure) and [Update Site Infrastructure](https://imagej.net/update-sites/infrastructure).
