---
title: Governance
description: Who makes decisions and who does the work in SciJava projects, and the leads and maintainers of each project in the SciJava software stack and pledge.
---

# Governance

SciJava projects are governed as [open source](open-source.md) projects. Everybody is welcome to contribute code, bug reports, documentation, and answers. Every project also needs leaders: people who maintain the software and make the key decisions.

## Authority and responsibility

Open source work is highly collaborative, so it matters to know who has **authority** (makes decisions) and who has **responsibility** (is pledged to do the work). The common roles are:

| Role | Meaning |
|---|---|
| Founder | Launched the project. Implies no current participation. |
| Lead | Makes final decisions. Often called a [benevolent dictator](http://catb.org/~esr/writings/homesteading/homesteading/ar01s16.html). |
| Maintainer | Keeps the project working: fixes bugs, merges contributions, and cuts releases. Makes day-to-day decisions and advises the lead on major ones. |
| Developer | Works on the project significantly or often, usually with push access. |
| Contributor | Helped with the project, now or in the past. Usually not involved in decisions. |

Leads discuss changes with serious impact on the community in [public channels](../about/index.md#community-channels) first.

Each SciJava component also declares its own team in its POM, with finer-grained roles such as `debugger`, `reviewer`, and `support`. See [Roles](roles.md).

## Project leadership

### SciJava software stack

| Project | Founders | Leads | Maintainers | Team |
|---|---|---|---|---|
| [SciJava](https://github.com/scijava) | [Josh Moore](https://github.com/joshmoore), [Curtis Rueden](https://github.com/ctrueden) | Curtis Rueden | Curtis Rueden | [GitHub](https://github.com/orgs/scijava/people) |
| [ImgLib2](https://imglib2.net/imglib2/) | [Stephan Saalfeld](https://github.com/axtimwalde), [Stephan Preibisch](https://github.com/StephanPreibisch) | [Tobias Pietzsch](https://github.com/tpietzsch) (see note), Stephan Preibisch, Stephan Saalfeld | Tobias Pietzsch, Curtis Rueden, Stephan Preibisch, Stephan Saalfeld | [GitHub](https://github.com/orgs/imglib/people) |
| [SCIFIO](https://scif.io/) | Curtis Rueden, [Kevin Eliceiri](https://github.com/eliceiri), [Mark Hiner-Weir](https://github.com/hinerm) | Curtis Rueden | Curtis Rueden | [GitHub](https://github.com/orgs/scifio/people) |
| [ImageJ2](https://imagej.net/software/imagej2) | Curtis Rueden, [Grant Harris](https://github.com/tnargsirrah), Kevin Eliceiri, Anne Carpenter, Rudolf Oldenbourg | Curtis Rueden | Curtis Rueden | [GitHub](https://github.com/orgs/imagej/people) |
| [Fiji](https://fiji.sc/) | [Johannes Schindelin](https://github.com/dscho), [Albert Cardona](https://github.com/acardona), [Pavel Tomancak](https://github.com/tomancak) | Curtis Rueden | Curtis Rueden | [GitHub](https://github.com/orgs/fiji/people) |
| [BigDataViewer](https://imglib2.net/bdv/) | Tobias Pietzsch | Tobias Pietzsch | Tobias Pietzsch, Stephan Preibisch | [GitHub](https://github.com/orgs/bigdataviewer/people) |
| [TrakEM2](https://imagej.net/plugins/trakem2) | Albert Cardona | Albert Cardona | Albert Cardona, Stephan Saalfeld, Curtis Rueden | [GitHub](https://github.com/orgs/trakem2/people) |
| [KNIME Image Processing](https://github.com/knime-ip) | [Christian Birkhold](https://github.com/dietzc), Martin Horn | Christian Birkhold | Christian Birkhold, Martin Horn | [GitHub](https://github.com/orgs/knime-ip/people) |

> **Note:** For ImgLib2, Tobias Pietzsch leads on day-to-day issues. Pietzsch, Preibisch, and Saalfeld vote on primary decisions, with Pietzsch breaking ties.

### SciJava pledge projects

Projects of the [SciJava pledge](../index.md#the-scijava-pledge) govern themselves:

| Project | Founders | Leads | Maintainers | Team |
|---|---|---|---|---|
| [ImageJ](https://imagej.net/software/imagej/) | [Wayne Rasband](https://imagej.net/people/rasband) | Wayne Rasband | Wayne Rasband, Curtis Rueden | [Release notes](https://imagej.net/ij/notes.html) |
| [Bio-Formats](https://www.openmicroscopy.org/bio-formats/) | Curtis Rueden, Kevin Eliceiri | [Melissa Linkert](https://github.com/melissalinkert) | Melissa Linkert, [Sébastien Besson](https://github.com/sbesson) | [GitHub](https://github.com/ome/bioformats/graphs/contributors) |
| [OMERO](https://www.openmicroscopy.org/omero/) | Josh Moore, Jean-Marie Burel, Chris Allan, Jason Swedlow | Josh Moore, Jean-Marie Burel, Chris Allan | | [GitHub](https://github.com/orgs/ome/people) |
| [CellProfiler](https://cellprofiler.org/) | [Lee Kamentsky](https://github.com/LeeKamentsky), Anne Carpenter | [Beth Cimini](https://github.com/bethac07) | Beth Cimini | [GitHub](https://github.com/orgs/CellProfiler/people) |
| [Icy](https://icy.bioimageanalysis.org/) | [Stéphane Dallongeville](https://github.com/Stephane-D), [Fabrice de Chaumont](https://github.com/Fab14), Jean-Christophe Olivo-Marin | Stéphane Dallongeville | Stéphane Dallongeville | [GitHub](https://github.com/orgs/Icy-imaging/people) |
| [Alida](https://imagej.net/software/alida) and [MiToBo](https://imagej.net/plugins/mitobo) | Stefan Posch, Birgit Möller | Stefan Posch, Birgit Möller | Stefan Posch, Birgit Möller | [GitHub](https://github.com/orgs/alida-hub/people) |

## Further reading

- OSS Watch's [governance models](http://oss-watch.ac.uk/resources/governancemodels).
- Eric S. Raymond's [Homesteading the Noosphere](http://catb.org/~esr/writings/homesteading/homesteading/) and [The Cathedral and the Bazaar](http://www.catb.org/esr/writings/cathedral-bazaar/cathedral-bazaar/).
