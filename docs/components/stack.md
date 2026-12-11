---
title: Software stack
description: How the SciJava software stack is divided into organizations, repositories, and Maven components.
---

# Software stack

The SciJava software stack is a collection of small, independently versioned components. They are grouped into GitHub organizations by layer and held together by one [Bill of Materials](../build/parent-poms.md).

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
    subgraph Core["Foundations"]
        direction LR
        SJ["scijava (org.scijava)"]
        IL["imglib (net.imglib2)"]
    end
    Core -->|"used by"| IJ["imagej (net.imagej)"]
    Core -->|"used by"| KN["knime-ip"]
    IJ -->|"used by"| SF["scifio (io.scif)"]
    SF -->|"used by"| FJ["fiji (sc.fiji)"]
    FJ --> BDV["bigdataviewer"]
    FJ --> TK["trakem2"]
    FJ --> TM["trackmate-sc"]
    FJ --> MB["mobie"]

    click SJ "https://github.com/scijava" "scijava on GitHub"
    click IL "https://github.com/imglib" "imglib on GitHub"
    click IJ "https://github.com/imagej" "imagej on GitHub"
    click SF "https://github.com/scifio" "scifio on GitHub"
    click FJ "https://github.com/fiji" "fiji on GitHub"
    click KN "https://github.com/knime-ip" "KNIME Image Processing on GitHub"
    click BDV "https://github.com/bigdataviewer" "BigDataViewer on GitHub"
    click TK "https://github.com/trakem2" "TrakEM2 on GitHub"
    click TM "https://github.com/trackmate-sc" "TrackMate on GitHub"
    click MB "https://github.com/mobie" "MoBIE on GitHub"
```

## Terms

- A **component** is one library or plugin: in Maven terms, one artifact, usually a JAR.
- A **project** is one component or a collection of related components.
- The **SciJava software stack** is the layered software built on SciJava foundations and development practices, from core libraries to applications and the tools built on them. It is what the diagram above shows.
- The **SciJava component collection** is the set of artifacts whose versions the `pom-scijava` BOM manages.

The **SciJava software stack** and **SciJava component collection** overlap but differ; see the [glossary](../glossary.md#scijava-software-stack).

## Organizations

Each organization holds one layer: a core library plus its extensions.

| Organization | groupId | Scope |
|---|---|---|
| [scijava](https://github.com/scijava) | `org.scijava` | General-purpose foundations: plugin framework, build infrastructure, scripting, Ops. |
| [imglib](https://github.com/imglib) | `net.imglib2` | N-dimensional image data model and algorithms. |
| [imagej](https://github.com/imagej) | `net.imagej` | ImageJ and ImageJ2: metadata-rich images and the application. |
| [scifio](https://github.com/scifio) | `io.scif` | Scientific image I/O and file formats. |
| [fiji](https://github.com/fiji) | `sc.fiji` | The Fiji distribution and its bundled plugins. |

**Litmus test for the `scijava` organization:** a component belongs there if it is more general than images. The one exception currently is `scijava-ops-image`, which builds SciJava Ops on ImgLib2.

## SciJava-based software

Many applications and tools build on the stack. Fiji is one major application, but not the only one: [KNIME Image Processing](https://github.com/knime-ip) builds on SciJava and ImgLib2 independenly of Fiji or ImageJ. Some Fiji-based tools are large enough to have their own GitHub organizations, such as [BigDataViewer](https://github.com/bigdataviewer), [TrakEM2](https://github.com/trakem2), [TrackMate](https://github.com/trackmate-sc), and [MoBIE](https://github.com/mobie). Many labs also maintain organizations of components built on SciJava.

The diagram above includes SciJava-based projects that have their own GitHub organization and follow the SciJava development process.

## One repository per component

Each component lives in its own Git repository with a single-module Maven build, and is versioned and released on its own. A few repositories, such as [scijava/scijava](https://github.com/scijava/scijava) and [scijava/scripting](https://github.com/scijava/scripting), group related components as modules of one Maven build. Each module there still has its own version and releases; see [Multi-module releases](../build/multi-module.md).

**Why:**

- Independent [versioning](../build/versioning.md) enables [release early, release often](../team/philosophy.md#release-early-release-often).
- Developers build only the components they care about. Maven fetches the rest.
- Each component keeps its own code, issues, pull requests, and docs.
- A uniform structure keeps shared tooling, such as [`scijava-scripts`](../build/ci-and-releasing.md), simple.

**Costs:**

- A change across components needs a separate commit or pull request in each.
- An issue affecting several components must be filed and cross-referenced in each tracker.
- Code is harder to find. Use [search.imagej.net](https://search.imagej.net/) for cross-repository code search.

Rule of thumb: separate repositories suit components with independent users and frequent releases. A multi-module repository suits a family of tightly coupled components that often change together, even when each keeps its own version.

## Design principles

These principles apply across the stack. See [Components](index.md) for the SciJava-layer libraries that embody them.

- **Modularity:** Libraries separate concerns so that developers depend only on what they need, not the whole stack.
- **UI independence:** Core libraries do not depend on `java.awt` or `javax.swing`. Any user interface can be built on top without changing library code.
- **Extensibility:** [SciJava Common](scijava-common.md) provides a strongly typed plugin framework, and its own core functionality is built from plugins. An annotation processor indexes plugins at compile time into `META-INF/json/org.scijava.plugin.Plugin`, so plugins are discovered at runtime without loading their classes.
