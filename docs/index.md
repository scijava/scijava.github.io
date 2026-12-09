---
title: SciJava Maintenance Documentation
description: Succinct technical handbook for maintaining the SciJava software stack, its Maven builds, BOM, and shared infrastructure.
---

# SciJava maintenance documentation

This site is the maintainer handbook for the SciJava software stack and the shared infrastructure maintained by the SciJava team.

> **Note:** Each SciJava-based application keeps its own user and developer guides. For ImageJ and Fiji, see [imagej.net](https://imagej.net/).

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

### SciJava-based software

Applications built on SciJava, such as [Fiji](https://fiji.sc/), maintain their own documentation and distribution infrastructure. See [Component architecture](libraries/architecture.md) for how they fit into the stack.

### Global verification testing

[uw-loci/website-tests](https://github.com/uw-loci/website-tests) runs daily public cram tests monitoring live endpoints across the services above (`maven.scijava.org`, `javadoc.scijava.org`, and `status.scijava.org`), along with related ImageJ services.

## Handbook sections

- **Team:** [Philosophy](team/philosophy.md), [Working together](team/working-together.md), and [Issues and milestones](team/issues-and-milestones.md).
- **Libraries:** [Component architecture](libraries/architecture.md), [Maven repositories](libraries/maven-and-repos.md), [Parent POMs and BOM](libraries/parent-poms.md), [Versioning](libraries/versioning.md), [CI and release scripts](libraries/ci-and-releasing.md), [Release lifecycle](libraries/lifecycle.md), [BOM validation (`pombast`)](libraries/pombast.md), and [Hosted Javadoc](libraries/javadoc.md).
- **Infrastructure:** [Hosting overview](infrastructure/hosting-overview.md).
- **Reference:** [Glossary](glossary.md) and [About SciJava](about/index.md).
