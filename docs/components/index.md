---
title: Components
description: The libraries, tools, and build infrastructure that make up the SciJava layer, and how they depend on each other.
---

# Components

The SciJava layer is the foundation of the [SciJava software stack](stack.md). Its components are general-purpose: nothing here is specific to images or to ImageJ. Most live in the [scijava](https://github.com/scijava) GitHub organization under the `org.scijava` Maven groupId.

The diagram shows the main Java libraries. Arrows point from a library to the libraries built on it. Click a node to open its page or repository.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 40
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    Pars["`parsington
expression parser`"]
    SJC["`SciJava Common
plugins, services, context`"]
    Ops["`SciJava Ops
algorithm framework`"]
    Ext["`Extensions
tables, search, plots, I/O`"]
    UI["`User interfaces
Swing, AWT`"]
    Scr["`Scripting
languages, Script Editor`"]
    Pars -->|"used by"| SJC
    Pars -->|"used by"| Ops
    SJC -->|"used by"| Ext
    SJC -->|"used by"| UI
    SJC -->|"used by"| Scr

    click Pars "https://github.com/scijava/parsington" "parsington on GitHub"
    click SJC "scijava-common/" "SciJava Common"
    click Ops "https://ops.scijava.org/" "SciJava Ops documentation"
    click Ext "#extensions" "Extensions"
    click UI "#user-interfaces" "User interfaces"
    click Scr "#scripting" "Scripting"
```

## Foundations

| Component | What it does |
|---|---|
| [SciJava Common](scijava-common.md) | Plugin framework and application container. Plugins are discovered automatically; services hold application state; modules and commands get typed inputs and outputs that any user interface can harvest. The base of ImageJ2, SCIFIO, and many other projects. |
| [parsington](https://github.com/scijava/parsington) | Mathematical expression parser with a configurable operator and function syntax. SciJava Common's `ParseService` is built on it. |

## Extensions

Each extension adds plugins and services to SciJava Common. Applications include the ones they need.

| Component | What it adds |
|---|---|
| [scijava-table](https://github.com/scijava/scijava-table) | Table data structures and their display and I/O. |
| [scijava-search](https://github.com/scijava/scijava-search) | A pluggable search framework, such as for finding commands by name. |
| [scijava-plot](https://github.com/scijava/scijava-plot) | Plot data structures, independent of any charting library. |
| [scijava-plugins-commands](https://github.com/scijava/scijava-plugins-commands) | Core commands for debugging, displays, I/O, and scripts. |
| [scijava-plugins-text-markdown](https://github.com/scijava/scijava-plugins-text-markdown), [scijava-plugins-text-plain](https://github.com/scijava/scijava-plugins-text-plain) | Text format plugins. |
| [scijava-io-http](https://github.com/scijava/scijava-io-http) | Reading data from HTTP locations. |
| [scijava-cache](https://github.com/scijava/scijava-cache) | Implementations of SciJava Common's cache interface. |
| [scijava-grab](https://github.com/scijava/scijava-grab) | Grabbing Maven dependencies at runtime, from scripts (`#@dependency`) or Java code. |
| [scijava-log-slf4j](https://github.com/scijava/scijava-log-slf4j) | Routing SciJava logging through SLF4J. |
| [batch-processor](https://github.com/scijava/batch-processor) | Running any script or command over many inputs. |
| [scijava-desktop](https://github.com/scijava/scijava-desktop) | Desktop integration: URI link schemes, desktop icons, file type associations, and single-instance enforcement. |

## User interfaces

SciJava Common defines user interfaces as plugins, so a library never depends on a specific UI toolkit.

| Component | Toolkit |
|---|---|
| [scijava-ui-swing](https://github.com/scijava/scijava-ui-swing) | Java Swing. The primary SciJava user interface, used by ImageJ2 and Fiji. |
| [scijava-ui-awt](https://github.com/scijava/scijava-ui-awt) | Java AWT. Shared pieces used by the Swing UI. |

Experimental UIs for [JavaFX](https://github.com/scijava/scijava-ui-javafx), [Apache Pivot](https://github.com/scijava/scijava-ui-pivot), and [SWT](https://github.com/scijava/scijava-ui-swt) also exist. The BOM does not manage them.

## Scripting

SciJava Common's scripting framework turns a script into a module: parameters declared at the top of a script become typed inputs and outputs, so any user interface can run it. The [scijava/scripting](https://github.com/scijava/scripting) repository holds the rest:

- **Language plugins** for Groovy, Python (via Jython or, through [scyjava](https://github.com/scijava/scyjava), CPython), JavaScript, Ruby, Clojure, BeanShell, Scala, Kotlin, R, MATLAB, and Java.
- **The Script Editor**, an editor and interpreter for all of these languages.
- **Code intelligence** (completion, hover, diagnostics) for the editor, over the Language Server Protocol.

## SciJava Ops

[SciJava Ops](https://ops.scijava.org/) is a framework for writing algorithms once and calling them from anywhere, with automatic matching and conversion of argument types. It lives in the [scijava/scijava](https://github.com/scijava/scijava) repository with the core libraries it builds on, such as `scijava-types` and `scijava-discovery`. `scijava-ops-image` provides image processing algorithms on ImgLib2. `scijava-legacy` connects Ops to SciJava Common.

## Python

[scyjava](https://github.com/scijava/scyjava) gives Python code access to Java classes and Maven artifacts, built on [JPype](https://jpype.readthedocs.io/) and [jgo](https://github.com/apposed/jgo). It is the basis of [PyImageJ](https://py.imagej.net/) and other Python bridges to Java libraries.

## Standalone utilities

These small libraries do not depend on SciJava Common, so any Java project can use them.

| Component | What it does |
|---|---|
| [native-lib-loader](https://github.com/scijava/native-lib-loader) | Extracting and loading native libraries packaged inside JARs. |
| [app-launcher](https://github.com/scijava/app-launcher) | Entry point for desktop applications: Java version checks and upgrades, and a splash window. |
| [ui-behaviour](https://github.com/scijava/ui-behaviour) | Configurable mappings from keyboard and mouse input to behaviors. |
| [scijava-optional](https://github.com/scijava/scijava-optional) | Named and default arguments for Java methods. |
| [swing-checkbox-tree](https://github.com/scijava/swing-checkbox-tree) | Check boxes in a Swing tree. |

## Build and release tooling

The SciJava layer also provides the tooling that every component in the stack builds and releases with. See [Build and release](../build/maven-and-repos.md).

| Component | What it does |
|---|---|
| [pom-scijava-base](https://github.com/scijava/pom-scijava-base), [pom-scijava](https://github.com/scijava/pom-scijava) | Parent POMs and the Bill of Materials. See [Parent POMs and BOM](../build/parent-poms.md). |
| [scijava-scripts](https://github.com/scijava/scijava-scripts) | CI and release scripts. See [CI and release scripts](../build/ci-and-releasing.md). |
| [scijava-maven-plugin](https://github.com/scijava/scijava-maven-plugin) | Maven goals and Enforcer rules for SciJava projects, such as checking for snapshot dependencies and installing an application's dependencies into a local copy. |
| [pombast](https://github.com/scijava/pombast) | BOM validation, status reports, and hosted Javadoc. See [BOM validation](../build/pombast.md). |
| [scijava-coding-style](https://github.com/scijava/scijava-coding-style) | Shared Eclipse code formatter settings. |
