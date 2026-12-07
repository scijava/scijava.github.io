---
title: Hosting Overview
description: High-level split between GitHub Pages sites, LOCI-hosted web services, and public endpoint monitoring.
---

# Hosting overview

SciJava and ImageJ web properties split across two hosting models: static sites deployed through **GitHub Pages**, and stateful or high-storage services hosted by **LOCI at the University of Wisconsin-Madison**.

> **Privacy boundary:** This handbook covers public architecture, protocols, and workflows only. Server inventories, configurations, and credentials stay private.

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
    GH["GitHub Pages (static)"] -->|"serves"| Static["`scijava.org, imagej.net
status.scijava.org, search.imagej.net`"]
    LOCI["`LOCI hosting
(Apache, Nexus, Typesense)`"] -->|"serves"| Dynamic["`maven.scijava.org, javadoc.scijava.org
sites.imagej.net, search.image.sc`"]
    Static -->|"daily cram tests"| Tests["uw-loci/website-tests"]
    Dynamic -->|"daily cram tests"| Tests
```

## Service ownership summary

| Service | Backing technology | Hosting model | Maintenance guide |
|---|---|---|---|
| [scijava.org](https://scijava.org/) | Zensical (`scijava/scijava.github.io`) | GitHub Pages | This repository |
| [status.scijava.org](https://status.scijava.org/) | `pombast` HTML and JSON (`scijava/pom-scijava` CI) | GitHub Pages | [BOM validation (pombast)](../libraries/pombast.md) |
| [imagej.net](https://imagej.net/) | Jekyll and Liquid (`imagej/imagej.github.io`) | GitHub Pages | [ImageJ wiki](imagej-wiki.md) |
| [search.imagej.net](https://search.imagej.net/) | Static portal (`imagej/search`) | GitHub Pages | [Search services](search.md) |
| [maven.scijava.org](https://maven.scijava.org/) | Sonatype Nexus behind Apache | LOCI | [Maven repositories](../libraries/maven-and-repos.md) |
| [javadoc.scijava.org](https://javadoc.scijava.org/) | Versioned HTML built by `pombast javadoc` | LOCI | [Hosted Javadoc](../libraries/javadoc.md) |
| [sites.imagej.net](https://sites.imagej.net/) | Apache HTTPS and WebDAV file store | LOCI | [ImageJ update sites](update-sites.md) |
| `search.image.sc` | Typesense (`uw-loci/search-image-sc`) | LOCI | [Search services](search.md) |

## Public endpoint monitoring

[uw-loci/website-tests](https://github.com/uw-loci/website-tests) runs daily GitHub Actions cram tests against public endpoints, redirects, and APIs across the services above so maintainers catch outages or broken redirects without needing shell access.
