---
title: Hosted Javadoc (javadoc.scijava.org)
description: Versioned, immutable, cross-linked Javadoc for every component the SciJava BOM manages.
---

# Hosted Javadoc (`javadoc.scijava.org`)

[javadoc.scijava.org](https://javadoc.scijava.org/) hosts API documentation for every component managed by `pom-scijava`, in every version managed by the `pom-scijava` releases on the site. `pombast javadoc` builds it from the `-javadoc` JARs that components publish with each release.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 34
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    Release["Component release (-javadoc.jar)"] -->|"unpacked by"| Tool["pombast javadoc"]
    BOM["pom-scijava release"] -->|"selects versions"| Tool
    Tool -->|"per version"| GAV["/groupId/artifactId/version/"]
    Tool -->|"per BOM release"| Union["/org.scijava/pom-scijava/version/"]
```

## What the site serves

- **One page tree per component version**, such as `/org.scijava/scijava-common/2.100.1/`. Each is written once and never changed.
- **One union per BOM release**, such as `/org.scijava/pom-scijava/45.1.0/`: a single index of every class the BOM manages. Each class page redirects to the component version that owns it.
- **Named unions** over parts of the BOM, such as all ImgLib2 components.
- **`latest` aliases**, such as `/org.scijava/scijava-common/latest/`, which always point to the newest version on the site. Link to these when you want readers to see current API.

## Rewinding in time

Each component's pages link to the exact versions of the dependencies it was built against, not the versions in the newest BOM. Following links from an old component therefore walks back in time to the API it actually used. Links never break or drift, and historical API contracts stay reproducible.

## Why not javadoc.io?

[javadoc.io](https://javadoc.io/) offers similar per-version browsing, but:

- It covers only Maven Central. Many SciJava-based components deploy to [maven.scijava.org](maven-and-repos.md).
- It offers no single link target for a whole BOM. The `javadoc` tool fetches an index for every link it is given, so linking each dependency separately adds minutes to every Javadoc build. One BOM union replaces hundreds of links.

## Current status

Publishing runs by hand on the server after each `pom-scijava` release. [`pom-scijava-base`](parent-poms.md) does not yet link builds to the BOM union, so by default, downstream Javadoc does not yet hyperlink to dependency classes.

For how the site is built and published, see the [javadoc.scijava.org README](https://github.com/scijava/javadoc.scijava.org#readme).
