---
title: SciJava
description: SciJava is a collaboration of scientific software projects, and the foundational Java libraries and build infrastructure they share.
---

# SciJava

SciJava is a collaboration of scientific software projects that cooperate and reuse code instead of each building their own foundations. It is also the software they share: general-purpose Java libraries for building extensible scientific applications, and the build and release infrastructure behind hundreds of components.

## Why SciJava exists

Scientific applications need many of the same things. Users want to extend them with plugins, automate them with scripts, and run them with or without a user interface. Scientists need results they can reproduce years later. Developers need many independently released components to keep working together.

SciJava solves these problems once, in libraries that are not specific to any one application or even to images. Projects with separate funding and governance build on the same foundation, so a fix or feature in one benefits all of them. See [About](about/index.md) for how the collaboration began.

## What the foundational SciJava layer includes

- **[SciJava Common](components/scijava-common.md):** a plugin framework and application container. Plugins are discovered automatically, and any behavior can be replaced by a plugin.
- **[Extensions and user interfaces](components/index.md):** tables, search, plots, I/O, and a Swing user interface, all built as plugins.
- **[Scripting](components/index.md#scripting):** script language plugins and the Script Editor. A script declares typed parameters and runs anywhere a command can.
- **[SciJava Ops](https://ops.scijava.org/):** a framework for writing algorithms once and calling them from anywhere.
- **[scyjava](https://github.com/scijava/scyjava):** access to Java libraries from Python.
- **[Build and release infrastructure](build/parent-poms.md):** parent POMs, a Bill of Materials of compatible versions, release scripts, compatibility testing, and hosted Javadoc.

See [Components](components/index.md) for the full picture.

## Who builds on SciJava

SciJava is the foundation of a [software stack](components/stack.md) of libraries, applications, and tools:

- **Libraries:**
    - ![](assets/icons/scijava.png) [SciJava](https://github.com/scijava), core libraries with functionality shared across applications and libraries
    - ![](assets/icons/imglib2.png) [ImgLib2](https://imglib2.net/imglib2/), a general-purpose, multidimensional image and data processing library
    - ![](assets/icons/scifio.png) [SCIFIO](https://scif.io/), an extensible library for scientific image format input and output
- **Applications:**
    - ![](assets/icons/fiji.png) [Fiji](https://fiji.sc/), an application and platform for multidimensional scientific image analysis, built around its [ImageJ2](https://imagej.net/software/imagej2) core
    - ![](assets/icons/knime.png) [KNIME Image Processing](https://github.com/knime-ip), nodes for [KNIME Analytics Platform](https://www.knime.com/knime-analytics-platform), built on SciJava and ImgLib2
- **Tools,** a few of many lab-maintained plugins:
    - ![](assets/icons/bigdataviewer.png) [BigDataViewer](https://imglib2.net/bdv/), a re-slicing browser for terabyte-sized multi-view image sequences
    - ![](assets/icons/trakem2.png) [TrakEM2](https://imagej.net/plugins/trakem2), a Fiji plugin for morphological data mining, three-dimensional modeling, and image stitching, registration, editing, and annotation
    - ![](assets/icons/trackmate.png) [TrackMate](https://imagej.net/plugins/trackmate), a Fiji plugin for tracking structures like cells
    - ![](assets/icons/mobie.png) [MoBIE](https://github.com/mobie), a Fiji plugin for exploring and sharing big multi-modal images and associated tabular data
- **Python packages:**
    - ![](assets/icons/pyimagej.png) [PyImageJ](https://py.imagej.net/), access to all SciJava functionality from Python, built on the [scyjava](https://github.com/scijava/scyjava) library

Each SciJava-based application keeps its own user and developer guides, as linked above.

## The SciJava pledge

SciJava is also a promise between projects. Projects that join the SciJava pledge agree to work together, reuse code, and synergize wherever possible, whether or not they build on SciJava libraries. Beyond the software stack above, they include:

- ![](assets/icons/ome.png) The [Open Microscopy Environment](https://www.openmicroscopy.org/) (OME), with:
    - ![](assets/icons/bio-formats.png) [Bio-Formats](https://www.openmicroscopy.org/bio-formats/), a library for reading and writing life sciences image file formats
    - ![](assets/icons/omero.png) [OMERO](https://www.openmicroscopy.org/omero/), a server and clients for managing, viewing, and analyzing image data
- ![](assets/icons/cellprofiler.png) [CellProfiler](https://cellprofiler.org/), software for measuring and analyzing cell images
- ![](assets/icons/icy.png) [Icy](https://icy.bioimageanalysis.org/), an open community platform for bioimage informatics
- ![](assets/icons/imagej.png) [ImageJ](https://imagej.net/software/imagej/), the original public-domain image processing program
- ![](assets/icons/micro-manager.png) [Micro-Manager](https://micro-manager.org/), software for controlling microscopes
- ![](assets/icons/vcell.png) [Virtual Cell](https://vcell.org/), a platform for modeling and simulating cell biology
- ![](assets/icons/scenery.png) [scenery](https://github.com/scenerygraphics/scenery), a framework for 3D and virtual reality visualization
- ![](assets/icons/alida.png) [Alida](https://imagej.net/software/alida) and ![](assets/icons/mitobo.png) [MiToBo](https://imagej.net/plugins/mitobo), a library for data analysis applications and a microscope image analysis toolbox built on it

Bio-Formats and the OMERO Java libraries are not built on SciJava, but the [SciJava BOM](build/parent-poms.md) manages their versions. That makes them part of the [SciJava component collection](glossary.md#scijava-component-collection): software in the stack builds against one consistent set of their releases.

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
