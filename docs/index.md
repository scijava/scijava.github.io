---
title: SciJava Maintenance Documentation
description: Succinct technical handbook for maintaining SciJava, Maven, BOM, and shared ImageJ ecosystem infrastructure.
---

# SciJava maintenance documentation

This site is the maintainer handbook for the SciJava software stack and the shared infrastructure maintained by the SciJava and UW-LOCI team.

> **Scope:** Maintainer guides live here on `scijava.org`. Community user guides and plugin-author tutorials live on [imagej.net](https://imagej.net/). Server inventories, configurations, and credentials stay private.

## Ecosystem map

Click any node to open its service or repository (nodes will link to handbook guide pages as each section lands).

### Build, release, and BOM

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
    Repos["Component repos"] -->|"releases"| Maven["`maven.scijava.org
Maven Central`"]
    Scripts["scijava-scripts"] -->|"CI & release"| Maven
    Base["pom-scijava-base"] -->|"parent POM"| BOM["pom-scijava"]
    Maven -->|"BOM versions"| BOM
    BOM -->|"pombast"| Javadoc["javadoc.scijava.org"]
    BOM -->|"pombast"| Status["status.scijava.org"]

    click Repos "https://github.com/scijava" "SciJava GitHub repositories"
    click Scripts "https://github.com/scijava/scijava-scripts" "scijava/scijava-scripts"
    click Base "https://github.com/scijava/pom-scijava-base" "scijava/pom-scijava-base"
    click Maven "https://maven.scijava.org/" "maven.scijava.org"
    click BOM "https://github.com/scijava/pom-scijava" "scijava/pom-scijava"
    click Javadoc "https://javadoc.scijava.org/" "javadoc.scijava.org"
    click Status "https://status.scijava.org/" "status.scijava.org"
```

### ImageJ update sites

Release JARs published to Maven are uploaded to update sites and discovered by the Fiji Updater through the curated catalog.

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
    Sites["sites.imagej.net"] -->|"db.xml.gz"| Fiji["Fiji Updater"]
    Catalog["list-of-update-sites"] -->|"sites.xml"| Fiji

    click Sites "https://sites.imagej.net/" "sites.imagej.net"
    click Catalog "https://github.com/imagej/list-of-update-sites" "imagej/list-of-update-sites"
    click Fiji "https://imagej.net/update-sites/" "ImageJ update sites"
```

### ImageJ wiki and search

Plugin sidebars on `imagej.net` also fetch released POM metadata from `maven.scijava.org` at page load.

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
    WikiRepo["imagej.github.io"] -->|"Jekyll"| Wiki["imagej.net"]
    Typesense["search-image-sc"] -->|"Typesense"| Wiki
    SearchRepo["imagej/search"] -->|"portal"| SearchWeb["search.imagej.net"]

    click WikiRepo "https://github.com/imagej/imagej.github.io" "imagej/imagej.github.io"
    click Typesense "https://github.com/uw-loci/search-image-sc" "uw-loci/search-image-sc"
    click Wiki "https://imagej.net/" "imagej.net"
    click SearchRepo "https://github.com/imagej/search" "imagej/search"
    click SearchWeb "https://search.imagej.net/" "search.imagej.net"
```

### Global verification testing

[uw-loci/website-tests](https://github.com/uw-loci/website-tests) runs daily public cram tests monitoring live endpoints across the services above (`maven.scijava.org`, `javadoc.scijava.org`, `status.scijava.org`, `sites.imagej.net`, `imagej.net`, and `search.imagej.net`).

## Planned handbook sections

This site is being built incrementally. Upcoming sections cover:

1. **Development and release (`/develop/`):** The five-phase release lifecycle, `maven.scijava.org` and Maven Central deployment, `pom-scijava-base` and `pom-scijava`, `scijava-scripts`, `pombast` (`melt`, `smelt`, `status`, `team`), and `javadoc.scijava.org`.
2. **Infrastructure and governance (`/infrastructure/`):** High-level hosting overview, ImageJ update site internals and registry PR practices, `imagej.net` wiki maintenance, and search services (`search.imagej.net` and `search-image-sc`).
3. **Glossary and about (`/glossary/`, `/about/`):** Shared term definitions with stable anchors and the SciJava collaboration overview.
