---
title: Reproducible Builds
description: Why SciJava components declare only release versions, and how to couple to snapshots temporarily during development.
---

# Reproducible builds

A build is **reproducible** if anyone can regenerate the exact same software from its source code. Science depends on this: other researchers must be able to rerun an analysis with the same software and inspect the methods that produced a result.

SciJava components declare **release versions only** for every dependency, plugin, and parent POM. Never `SNAPSHOT`, `LATEST`, or version ranges. Code that builds today should build the same way years from now. [`pom-scijava-base`](parent-poms.md#what-pom-scijava-base-configures-and-enforces) enforces this.

This also keeps `main` always ready to release, makes `git bisect` reliable, and helps new developers, because things work out of the box.

## Snapshot couplings during development

To develop several components in parallel, a topic branch may temporarily depend on a snapshot by overriding a version property:

```xml
<properties>
  <scijava-common.version>LATEST</scijava-common.version>
  <enforcer.skip>true</enforcer.skip> <!-- ONLY while depending on a SNAPSHOT -->
</properties>
```

Rewrite such commits before merging, so every commit on `main` builds reproducibly. See the [release lifecycle](lifecycle.md#phase-1-in-development-topic-branch).
