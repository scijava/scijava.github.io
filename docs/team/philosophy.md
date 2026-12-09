---
title: Philosophy
description: The biases that guide how SciJava projects are developed, released, and supported.
---

# Philosophy

SciJava projects follow a set of biases learned over decades of development. They explain why the rest of this handbook looks the way it does. [Working together](working-together.md) turns them into day-to-day practice.

## Open source, open process

SciJava is an open source *project* with an open development *process*, not just an open source *product*. Public money funds much of the work, so we keep it transparent: public [source repositories](https://github.com/scijava), public [issue trackers](working-together.md#issues-are-the-public-plan), public [discussion channels](../about/index.md#community-channels), and a [community-editable wiki](https://imagej.net/editing). We like [doing it in public](https://blog.codinghorror.com/how-to-stop-sucking-and-be-awesome-instead/).

## Attention is the scarcest resource

Working in public does not mean broadcasting everything. Every notification, comment, and request interrupts someone, and interruptions add up fast across a community this size. We keep our work visible to anyone who goes looking, and we interrupt people only when it is worth their time. See [Asking for attention](working-together.md#asking-for-attention).

## Independent learning

> Tell me and I forget. Teach me and I remember. Involve me and I learn. (Xunzi)

We want people not only to solve their problem, but to learn how to solve the next one. Answers on public channels often start with "What have you tried?" or a request for a [minimal reproducible example](https://imagej.net/discuss/bugs#bug-reporting-best-practices). A good rule of thumb for askers is to put as much effort into the question as they expect in the reply. Responders encourage that, cordially. A good answer includes a solution, how it was found, and how to adapt it.

## Extensibility

The SciJava [plugin framework](https://github.com/scijava/scijava-common) lets anyone extend the system, including with new types of plugins. Applications built on it are platforms, not closed products. New capability should arrive as plugins and components that others can build on in turn.

## Interoperability

SciJava extends Java's "write once, run anywhere" in new directions. Algorithms, I/O, and commands written once should work across the [applications and bridges](../about/index.md#ecosystem-consumers) that consume SciJava, from desktop Fiji to Python.

## Compatibility

Backward compatibility is a core goal. Existing plugins, macros, and scripts must keep working with new versions. Mature components follow [Semantic Versioning](https://semver.org/) and break public API only with a major version bump. The [ImageJ legacy layer](https://imagej.net/libs/imagej-legacy) exists so that decades of ImageJ 1.x plugins keep running.

## Release early, release often

Following [Boyd's Law of Iteration](https://blog.codinghorror.com/boyds-law-of-iteration/), speed of iteration beats quality of iteration. That does not mean we ignore quality. It means more releases, guided by user feedback, move a project forward faster than careful but rare ones.

- Each component is versioned and released independently, from a `main` branch that is always release-ready. See the [release lifecycle](../libraries/lifecycle.md).
- A release takes minutes, so bug fixes reach users quickly.
- The [BOM](../libraries/parent-poms.md) declares which component versions work together, and [`pombast`](../libraries/pombast.md) checks that they do.

The alternative is a "big bang" release with one version number for the whole stack. It communicates compatibility clearly, but releases are slower and fixes wait longer.

## Convention over configuration

Modularity brings complexity. Sensible defaults keep it manageable. Every component uses the same build tool ([Maven](../libraries/maven-and-repos.md)), the same [parent POM](../libraries/parent-poms.md), and the same [CI and release scripts](../libraries/ci-and-releasing.md). A maintainer who knows one repository can work in any of them.

## Less is more

Every line of code, document, and process is something to maintain. We favor the small, direct fix over ceremony. Contributors and users generally prefer a fast, working fix to an elaborate review cycle.

## Why Java?

Java runs the same compiled code on Windows, macOS, and Linux, performs comparably to native code, and is easy to profile and debug. Every program doubles as a library. Above all, Java makes ImageJ accessible to the scientists who extend it. See also LOCI's [Why Java?](https://uw-loci.github.io/why-java) page.
