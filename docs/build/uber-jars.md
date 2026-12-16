---
title: Uber-JARs
description: Why SciJava recommends against uber-JARs, what goes wrong with each way of building one, and what to do if you need one anyway.
---

# Uber-JARs

An **uber-JAR** (also called a fat JAR, or JAR with dependencies) bundles a Java program and all of its dependencies into one file.

**We recommend against uber-JARs.** They cause many problems for downstream code. Publish ordinary JARs to a [Maven repository](maven-and-repos.md) instead, and let each consumer's build tool gather the dependencies.

## What goes wrong

- **Version clashes.** If downstream code uses a library that is also embedded in your uber-JAR, two copies end up on the classpath. The result is often a `NoSuchMethodError` or `NoClassDefFoundError` at runtime.
- **All or nothing.** Consumers cannot take only the parts they need, or upgrade one dependency.
- **Bigger updates.** Every change means shipping the whole bundle again.
- **Lost plugins.** Files with the same path in several JARs overwrite each other. SciJava lists plugins in `META-INF/json/org.scijava.plugin.Plugin`, so a naive merge makes most plugins disappear.

## Ways to build one

| Approach | Advantage | Problem | Tool |
|---|---|---|---|
| **Unshaded:** unpack every JAR and repack into one | Works with Java's default class loader | Version clashes, and files with the same path overwrite each other | [Maven Assembly Plugin](https://maven.apache.org/plugins/maven-assembly-plugin/) |
| **Shaded:** the same, but rename the packages of dependencies | Avoids some version clashes | Files with the same path still overwrite each other, unless merged | [Maven Shade Plugin](https://maven.apache.org/plugins/maven-shade-plugin/) |
| **JAR of JARs:** embed the JARs whole | No clashes, and no files lost | Needs a special class loader, which makes class loading problems harder to debug | Eclipse's JAR exporter |

## If you need one anyway

An uber-JAR can make sense for delivering a finished application, or for using Java code from a non-Java program. Never publish one as a library.

With the Maven Shade Plugin, merge the SciJava plugin index rather than letting one copy win:

```xml
<transformers combine.children="append">
  <transformer implementation="org.apache.maven.plugins.shade.resource.AppendingTransformer">
    <resource>META-INF/json/org.scijava.plugin.Plugin</resource>
  </transformer>
</transformers>
```

Add one `<transformer>` for each such file, since wildcards are not supported. Other annotation indexes under `META-INF/json/` need the same treatment, for example `META-INF/json/mpicbg.spim.data.generic.sequence.ImgLoaderIo` for BigDataViewer image loaders. [BigStitcher's POM](https://github.com/PreibischLab/BigStitcher/blob/eb1cc4af404ae83715135894920ed9c3b5e42385/pom.xml#L208) is a complete example.

## Further reading

- [What is an uber-JAR?](https://stackoverflow.com/q/11947037) on Stack Overflow
