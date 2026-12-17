---
title: Coding style
description: How SciJava code is designed, named, ordered, formatted, and commented, and how to apply the shared code formatter.
---

# Coding style

We work to keep the SciJava codebase clean, consistent, and easy to read.

This page covers source code. For commits and branches, see [Commits and history](working-together.md#commits-and-history).

## Interface-driven design

Public interfaces, enumerations, and constants form the basis of SciJava's API contract with downstream code. Code against interfaces where possible. See also [Versioning](../build/versioning.md#what-counts-as-public-api).

## Naming

Name classes the way the Java standard library does.

- No `I` prefix for interfaces, and no `Impl` suffix for implementations.
- Prefix abstract superclasses with `Abstract`, and canonical implementations with `Default`.

For example, the `Display` interface is implemented by the abstract superclass `AbstractDisplay`, which `DefaultDisplay` extends.

## Clarity over cleverness

Avoid clever or obfuscated solutions. They are much harder to understand and maintain.

## Javadoc and comments

Write Javadoc as you add code, rather than leaving it for later. The goal is Javadoc for every public type. It must render correctly as HTML, so do not rely on whitespace in the source for layout.

Comment only where the code needs it. These tokens have specific meanings:

| Token   | Use it for                                                                                             |
|---------|--------------------------------------------------------------------------------------------------------|
| `NB`    | Code that may be unintuitive or surprising, with an explanation.                                       |
| `HACK`  | Code that is less than ideal but necessary in practice.                                                |
| `FIXME` | Code that is wrong or broken and needs repair soon. Include the initials of the responsible developer. |
| `TODO`  | Work that is needed, but not urgently.                                                                 |
| `TEMP`  | Temporary code to remove as soon as possible.                                                          |

## Formatting

The [scijava-coding-style](https://github.com/scijava/scijava-coding-style) component defines the formatting rules. Projects that extend `pom-scijava` can apply them from the command line:

```shell
mvn formatter:format
mvn impsort:sort
```

ImgLib2 projects use a different style. They set the `scijava.coding-style` property to `imglib2` in their POM.

To format code in Eclipse instead, download the `.epf` preferences file from [scijava-coding-style](https://github.com/scijava/scijava-coding-style), import it with *File > Import > Preferences*, and run *Source > Clean Up*. For IntelliJ IDEA, see [Code style profiles](https://imagej.net/develop/intellij#code-style-profiles) on imagej.net.

CI does not apply these rules.

## Order of code blocks

Order the members of a class like this:

1. Public constants (`public static final`).
2. Non-public constants.
3. Static fields.
4. Static initializer, if needed.
5. Instance fields.
6. Constructors.
7. New public methods of this class.
8. Public methods that override a superclass.
9. Public methods that implement an interface, in the order the interface declares them.
10. Public static methods, labeled `-- Utility methods --`.
11. Protected event handlers, labeled `-- Event handlers --`.
12. Other protected methods, labeled `-- Internal methods --`.
13. Private methods, labeled `-- Helper methods --`.
14. Deprecated methods, labeled `-- Deprecated methods --`.
15. Inner types, labeled `-- Helper classes --`.

Group and label the methods of each superclass and interface separately, for example `// -- LogService methods --`.

Even though modern IDEs provide a lot of functionality for understanding where methods and variables come from, we still believe this ordering makes it easier to find what you are looking for in code.

## Private over protected

Prefer private fields and methods to protected ones.

- **Protected members are API.** Subclasses in other projects depend on them, so too many of them lock in the current internal design.
- **Protected fields cannot be controlled.** A getter and setter can validate, restrict, or notify. A field cannot.
- **Field access cannot be intercepted.** Not even a bytecode library can reliably add behavior later when outside code reads or writes a field. ImageJ2 hit this problem with the original ImageJ: when a plugin changes a non-private ImageJ field, ImageJ2 cannot tell that it must update its matching state. We still have essentially no solution to this dilemma (the best we have come up with so far is polling, which is complex and error prone).

Simple data structures in the style of `java.awt.Rectangle` are a reasonable exception. So are event handler methods, which are protected to avoid unused method warnings and to let subclasses override them.

## Default interface methods

Prefer default interface methods to abstract base classes where feasible. It is often possible to avoid an abstract base class altogether, or minimize it to only object state fields and the methods manipulating them.
