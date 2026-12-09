---
title: SciJava
description: SciJava is a collaboration of scientific software projects, and the foundational Java libraries and build infrastructure they share.
---

# SciJava

SciJava is a collaboration of scientific software projects that cooperate and reuse code instead of each building their own foundations. It is also the software they share: general-purpose Java libraries for building extensible scientific applications, and the build and release infrastructure behind hundreds of components.

## Why SciJava exists

Scientific applications need many of the same things. Users want to extend them with plugins, automate them with scripts, and run them with or without a user interface. Scientists need results they can reproduce years later. Developers need many independently released components to keep working together.

SciJava solves these problems once, in libraries that are not specific to any one application or even to images. Projects with separate funding and governance build on the same foundation, so a fix or feature in one benefits all of them. See [About](about/index.md) for how the collaboration began.

## What is in it

- **[SciJava Common](components/scijava-common.md):** a plugin framework and application container. Plugins are discovered automatically, and any behavior can be replaced by a plugin.
- **[Extensions and user interfaces](components/index.md):** tables, search, plots, I/O, and a Swing user interface, all built as plugins.
- **[Scripting](components/index.md#scripting):** script language plugins and the Script Editor. A script declares typed parameters and runs anywhere a command can.
- **[SciJava Ops](https://ops.scijava.org/):** a framework for writing algorithms once and calling them from anywhere.
- **[scyjava](https://github.com/scijava/scyjava):** access to Java libraries from Python.
- **[Build and release infrastructure](build/parent-poms.md):** parent POMs, a Bill of Materials of compatible versions, release scripts, compatibility testing, and hosted Javadoc.

See [Components](components/index.md) for the full picture.

## Who builds on SciJava

SciJava is the foundation of a [software stack](components/stack.md) of libraries, applications, and tools:

- **Applications:** [Fiji](https://fiji.sc/), the flagship, and [ImageJ2](https://imagej.net/software/imagej2), which it extends. [KNIME Image Processing](https://github.com/knime-ip) builds on SciJava and ImgLib2 without ImageJ.
- **Libraries:** [ImgLib2](https://imglib2.net/) for N-dimensional image data, and [SCIFIO](https://scif.io/) for scientific image I/O.
- **Tools:** [BigDataViewer](https://github.com/bigdataviewer), [TrakEM2](https://github.com/trakem2), [TrackMate](https://github.com/trackmate-sc), [MoBIE](https://github.com/mobie), and many lab-maintained plugins.
- **Python bridges:** [PyImageJ](https://py.imagej.net/), built on scyjava.

> **Note:** Each SciJava-based application keeps its own user and developer guides. For ImageJ and Fiji, see [imagej.net](https://imagej.net/).

## Where to start

- **Use the libraries in a Java project:** inherit from the [`pom-scijava` parent POM](build/parent-poms.md), then depend on the [components](components/index.md) you need, without declaring their versions.
- **Use Java libraries from Python:** start with [scyjava](https://github.com/scijava/scyjava).
- **Extend an application:** write plugins for it. For ImageJ and Fiji, see [Developing ImageJ](https://imagej.net/develop/).
- **Contribute:** read the [Philosophy](team/philosophy.md) and how we work [together](team/working-together.md), then find an [issue](team/issues-and-milestones.md) or ask on the [forum](https://forum.image.sc/).
- **Maintain components:** follow a change from commit to release in the [release lifecycle](build/lifecycle.md).

## How components are built and released

Every component in the stack shares the same build and release path. Click a node to open its page.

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

    click Repos "build/lifecycle/" "Development and release lifecycle"
    click Scripts "build/ci-and-releasing/" "CI and release scripts"
    click Base "build/parent-poms/" "Parent POMs and the SciJava BOM"
    click Maven "build/maven-and-repos/" "Maven repositories and deployment"
    click BOM "build/parent-poms/" "Parent POMs and the SciJava BOM"
    click Javadoc "build/javadoc/" "Hosted Javadoc (javadoc.scijava.org)"
    click Status "build/pombast/" "BOM validation with pombast"
```
