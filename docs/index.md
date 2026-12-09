---
title: SciJava Maintenance Documentation
description: Succinct technical handbook for maintaining SciJava, Maven, BOM, and shared ImageJ ecosystem infrastructure.
---

# SciJava maintenance documentation

This site is the maintainer handbook for the SciJava software stack and the shared infrastructure maintained by the SciJava team.

> **Note:** Community user guides and tutorials for Fiji plugin authors can be found on [imagej.net](https://imagej.net/).

## Ecosystem map

Click any node to open its handbook guide.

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

    click Repos "libraries/lifecycle/" "Development and release lifecycle"
    click Scripts "libraries/ci-and-releasing/" "CI and release scripts"
    click Base "libraries/parent-poms/" "Parent POMs and the SciJava BOM"
    click Maven "libraries/maven-and-repos/" "Maven repositories and deployment"
    click BOM "libraries/parent-poms/" "Parent POMs and the SciJava BOM"
    click Javadoc "libraries/javadoc/" "Hosted Javadoc (javadoc.scijava.org)"
    click Status "libraries/pombast/" "BOM validation with pombast"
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

    click Sites "infrastructure/update-sites/" "ImageJ update sites and registry"
    click Catalog "infrastructure/update-sites/" "ImageJ update sites and registry"
    click Fiji "infrastructure/update-sites/" "ImageJ update sites and registry"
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

    click WikiRepo "infrastructure/imagej-wiki/" "ImageJ wiki (imagej.net)"
    click Typesense "infrastructure/search/" "Search services"
    click Wiki "infrastructure/imagej-wiki/" "ImageJ wiki (imagej.net)"
    click SearchRepo "infrastructure/search/" "Search services"
    click SearchWeb "infrastructure/search/" "Search services"
```

### Global verification testing

[uw-loci/website-tests](https://github.com/uw-loci/website-tests) runs daily public cram tests monitoring live endpoints across the services above (`maven.scijava.org`, `javadoc.scijava.org`, `status.scijava.org`, `sites.imagej.net`, `imagej.net`, and `search.imagej.net`).

## Handbook sections

- **Team:** [Philosophy](team/philosophy.md), [Working together](team/working-together.md), and [Issues and milestones](team/issues-and-milestones.md).
- **Libraries:** [Component architecture](libraries/architecture.md), [Maven repositories](libraries/maven-and-repos.md), [Parent POMs and BOM](libraries/parent-poms.md), [Versioning](libraries/versioning.md), [CI and release scripts](libraries/ci-and-releasing.md), [Release lifecycle](libraries/lifecycle.md), [BOM validation (`pombast`)](libraries/pombast.md), and [Hosted Javadoc](libraries/javadoc.md).
- **Infrastructure:** [Hosting overview](infrastructure/hosting-overview.md), [ImageJ update sites](infrastructure/update-sites.md), [ImageJ wiki (`imagej.net`)](infrastructure/imagej-wiki.md), and [Search services](infrastructure/search.md).
- **Reference:** [Glossary](glossary.md) and [About SciJava](about/index.md).
