---
title: About SciJava
description: SciJava collaboration overview, founding history, ecosystem consumers, and community channels.
---

# About SciJava

SciJava is a collaborative effort providing reusable Java software libraries and shared release infrastructure for scientific computing, with a primary focus on bioimage analysis.

## Origin and collaboration pledge

SciJava began during the [2011 Fiji Hackathon in Dresden](https://imagej.net/news/2011-12-14-fiji-hackathon-in-dresden) as a shared foundation across independent scientific software projects. Participating projects carry separate funding and governance, yet cooperate on common libraries, modular plugin architecture, and interoperable tooling rather than duplicating core infrastructure.

## Ecosystem consumers

Core SciJava libraries (`scijava-common`, `pom-scijava`, `scijava-ops`, `scyjava`) and build tooling are used by a wide set of applications and bridges:

- **Desktop applications:** [Fiji](https://fiji.sc/), [ImageJ2](https://imagej.net/software/imagej2), [KNIME Image Processing](https://www.knime.com/), [CellProfiler](https://cellprofiler.org/), [Icy](https://icy.bioimageanalysis.org/), [OMERO](https://www.openmicroscopy.org/omero/), and [Virtual Cell](https://vcell.org/).
- **Core scientific libraries:** [ImgLib2](https://imglib2.net/), [SCIFIO](https://scif.io/), [Bio-Formats](https://www.openmicroscopy.org/bio-formats/), and [FLIMLib](https://flimlib.github.io/).
- **Python and interprocess bridges:** [PyImageJ](https://py.imagej.net/), [ScyJava](https://github.com/scijava/scyjava), [jgo](https://github.com/apposed/jgo), and [Appose](https://github.com/apposed/appose).

## Where documentation lives

- **Maintainer handbook ([scijava.org](https://scijava.org/)):** Release engineering, parent POMs, `pombast`, hosted Javadoc, and team practices that apply across the SciJava software stack.
- **Application documentation:** Each SciJava-based application documents itself. For example, [imagej.net](https://imagej.net/) covers ImageJ and Fiji user guides, plugin development tutorials, and ImageJ-specific infrastructure such as update sites.
- **Code and API reference:** Exhaustive CLI flags, POM properties, and API docs live in each [GitHub repository](https://github.com/scijava) and on [javadoc.scijava.org](https://javadoc.scijava.org/).

## Community channels

- **Source repositories:** [github.com/scijava](https://github.com/scijava)
- **Public Q&A forum:** [forum.image.sc](https://forum.image.sc/)
- **Developer chat:** [imagesc.zulipchat.com](https://imagesc.zulipchat.com/)
