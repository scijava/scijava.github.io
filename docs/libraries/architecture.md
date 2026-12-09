---
title: Component architecture
description: How the SciJava software stack is divided into organizations, repositories, and Maven components, and why its builds are reproducible.
---

# Component architecture

The SciJava software stack is a collection of small, independently versioned components. They are grouped into GitHub organizations by layer and held together by one [Bill of Materials](parent-poms.md).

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

The two overlap but differ. See the [glossary](../glossary.md#scijava-software-stack).

## Organizations

Each organization holds one layer: a core library plus its extensions, developed by its own team.

| Organization | groupId | Scope |
|---|---|---|
| [scijava](https://github.com/scijava) | `org.scijava` | General-purpose foundations: plugin framework, build infrastructure, scripting, Ops. |
| [imglib](https://github.com/imglib) | `net.imglib2` | N-dimensional image data model and algorithms. |
| [imagej](https://github.com/imagej) | `net.imagej` | ImageJ and ImageJ2: metadata-rich images and the application. |
| [scifio](https://github.com/scifio) | `io.scif` | Scientific image I/O and file formats. |
| [fiji](https://github.com/fiji) | `sc.fiji` | The Fiji distribution and its bundled plugins. |

**Litmus test for the `scijava` organization:** a component belongs there if it is more general than ImageJ. Nearly everything in it is more general than images. The one exception is `scijava-ops-image`, which builds SciJava Ops on ImgLib2.

## SciJava-based software

Many applications and tools build on the stack. Fiji is the flagship, but not the only one: [KNIME Image Processing](https://github.com/knime-ip) builds on SciJava and ImgLib2 without ImageJ. Some Fiji-based tools are large enough to have their own GitHub organizations, such as [BigDataViewer](https://github.com/bigdataviewer), [TrakEM2](https://github.com/trakem2), [TrackMate](https://github.com/trackmate-sc), and [MoBIE](https://github.com/mobie). Many labs also maintain organizations of components built on SciJava.

The diagram above includes SciJava-based projects that have their own GitHub organization and follow the SciJava development process.

## One repository per component

Each component lives in its own Git repository with a single-module Maven build, and is versioned and released on its own.

**Why:**

- Independent [versioning](versioning.md) enables [release early, release often](../team/philosophy.md#release-early-release-often).
- Developers build only the components they care about. Maven fetches the rest.
- Each component keeps its own code, issues, pull requests, and docs.
- A uniform structure keeps shared tooling, such as [`scijava-scripts`](ci-and-releasing.md), simple.

**Costs:**

- A change across components needs a separate commit or pull request in each.
- An issue affecting several components must be filed and cross-referenced in each tracker.
- Code is harder to find. Use [search.imagej.net](https://search.imagej.net/) for cross-repository code search.

Rule of thumb: multi-module repositories suit "big bang" software that is versioned in lockstep. Separate repositories suit independent, frequent releases.

## Design principles

- **Modularity:** Libraries separate concerns so that developers depend only on what they need, not the whole stack.
- **UI independence:** Core libraries do not depend on `java.awt` or `javax.swing`. Any user interface can be built on top without changing library code.
- **Extensibility:** [scijava-common](https://github.com/scijava/scijava-common) provides a strongly typed plugin framework, and its own core functionality is built from plugins. An annotation processor indexes plugins at compile time into `META-INF/json/org.scijava.plugin.Plugin`, so plugins are discovered at runtime without loading their classes.

## Reproducible builds

A build is **reproducible** if anyone can regenerate the exact same software from its source code. Science depends on this: other researchers must be able to rerun an analysis with the same software and inspect the methods that produced a result.

SciJava components declare **release versions only** for every dependency, plugin, and parent POM. Never `SNAPSHOT`, `LATEST`, or version ranges. Code that builds today should build the same way years from now. [`pom-scijava-base`](parent-poms.md#what-pom-scijava-base-configures-and-enforces) enforces this.

This also keeps `main` always ready to release, makes `git bisect` reliable, and helps new developers, because things work out of the box.

### Snapshot couplings during development

To develop several components in parallel, a topic branch may temporarily depend on a snapshot by overriding a version property:

```xml
<properties>
  <scijava-common.version>LATEST</scijava-common.version>
  <enforcer.skip>true</enforcer.skip> <!-- ONLY while depending on a SNAPSHOT -->
</properties>
```

Rewrite such commits before merging, so every commit on `main` builds reproducibly. See the [release lifecycle](lifecycle.md#phase-1-in-development-topic-branch).
