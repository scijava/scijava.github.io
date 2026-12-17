---
title: SciJava Common
description: The SciJava plugin framework and application container, its core services, and its UI-independent menu system.
---

# SciJava Common

[SciJava Common](https://github.com/scijava/scijava-common) is a plugin framework and application container for building modular, extensible Java applications. [ImageJ2](https://imagej.net/software/imagej2), [SCIFIO](https://scif.io/), and many other projects build on it.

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
    Code["`Plugin classes
@Plugin annotations`"] -->|"indexed at compile time"| Ctx["Application context"]
    Ctx -->|"discovers"| Plg["Plugins"]
    Ctx -->|"holds"| Svc["Services"]
```

## Plugin framework

Everything in SciJava Common is a plugin, including its own core functionality. This keeps every behavior replaceable.

- **Declaring a plugin:** annotate a class with `@Plugin(type = SomeType.class)`. Plugins can be typed by any interface, so new kinds of plugins need no changes to the framework.
- **Discovery:** an annotation processor writes an index of plugins to `META-INF/json/org.scijava.plugin.Plugin` at compile time. At runtime, SciJava Common reads every such index on the classpath, so plugins are found without loading their classes. The idea comes from [SezPoz](https://github.com/jglick/sezpoz/).
- **Priority:** when several plugins can handle the same request, the one with the highest priority wins. An application overrides a default behavior by adding a plugin with a higher priority.

## Application context

All program state lives in an **application context** (`org.scijava.Context`), not in global singletons. Several contexts can coexist in one JVM, which keeps code testable and embeddable.

A context is a collection of **services**. Each service is defined by an interface and implemented as a plugin, so applications can replace any service. Services hold related state and functionality, and communicate through an event bus.

Some core services:

| Service                           | Responsibility                                                                               |
|-----------------------------------|----------------------------------------------------------------------------------------------|
| `PluginService`                   | Tracks available plugins.                                                                    |
| `ModuleService`, `CommandService` | Tracks modules and commands, and runs them.                                                  |
| `ScriptService`                   | Tracks script languages and runs scripts as modules.                                         |
| `EventService`                    | Publishes events and lets interested parties subscribe.                                      |
| `IOService`                       | Opens and saves data with format plugins.                                                    |
| `ConvertService`                  | Converts objects between types.                                                              |
| `UIService`                       | Discovers and launches user interfaces.                                                      |
| `DisplayService`                  | Tracks displays and creates new ones to show data.                                           |
| `MenuService`                     | Builds the application's menu structure.                                                     |
| `OptionsService`, `PrefService`   | Manages settings and persisted preferences.                                                  |
| `LogService`, `StatusService`     | Logs messages (see [Logging](logging.md)) and reports progress.                              |
| `ThreadService`                   | Manages multithreading.                                                                      |
| `AppService`, `PlatformService`   | Tracks the applications in the context, and adapts to the operating system and Java version. |

See the [Javadoc](https://javadoc.scijava.org/org.scijava/scijava-common/latest/) for the full set. Downstream layers add their own: ImageJ2 adds services for datasets and overlays, and SCIFIO adds a service for file formats.

## Modules

A **module** is an executable unit with typed inputs and outputs, such as a command plugin or a script. A user interface harvests missing inputs, for example by generating a dialog, then runs the module and displays its outputs. The same module therefore runs unchanged in a desktop UI, a headless batch job, or a call from Python.

## Menus

The menu system has layers, so each one can be overridden without touching the others.

1. **Modules** declare a `menuPath`, saying where they belong, and a `menuRoot`, saying which menu they belong in (by default the main application menu).
2. **`MenuService`** builds a UI-independent tree of `ShadowMenu` objects for each menu root.
3. **User interfaces** turn a `ShadowMenu` into toolkit-specific menus. For example, `SwingJMenuBarCreator` maintains a Swing `JMenuBar`.

When modules are added, removed, or changed, `MenuService` updates its trees and publishes a matching event (`MenusAddedEvent`, `MenusRemovedEvent`, `MenusUpdatedEvent`), so every UI stays in sync.

## Further reading

- [SciJava Common presentation](https://scijava.org/scijava-common/scijava-common.html)
- [ImageJ tutorials](https://github.com/imagej/tutorials), which include SciJava plugin and service examples
- [Source code](https://github.com/scijava/scijava-common)
