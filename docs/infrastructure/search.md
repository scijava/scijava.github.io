---
title: Search Services (search.imagej.net and Typesense)
description: Architecture and maintenance boundaries across search.imagej.net, search.image.sc Typesense, and in-app scijava-search.
---

# Search services

Three distinct tools carry the word "search" across the SciJava and ImageJ ecosystem. Keeping their boundaries clear avoids editing the wrong repository during maintenance.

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
flowchart LR
    PortalRepo["imagej/search"] -->|"GitHub Pages"| Portal["search.imagej.net (web portal)"]
    TSRepo["uw-loci/search-image-sc"] -->|"Typesense"| Wiki["imagej.net search bar"]
    JavaRepo["scijava/scijava-search"] -->|"Maven JAR"| App["Fiji / SciJava desktop search"]
```

## Comparing the three search systems

| System | Repository | Runtime and audience |
|---|---|---|
| [search.imagej.net](https://search.imagej.net/) | [imagej/search](https://github.com/imagej/search) | Static GitHub Pages web portal querying ImageJ and SciJava documentation, GitHub code, and Javadocs. |
| `search.image.sc` (`imagej.net` search) | [uw-loci/search-image-sc](https://github.com/uw-loci/search-image-sc) | UW-LOCI hosted **Typesense** backend (`search.image.sc:8108`) powering the InstantSearch.js search bar embedded in `imagej.net`. |
| In-app search bar | [scijava/scijava-search](https://github.com/scijava/scijava-search) | Java library (`org.scijava:scijava-search`) implementing `SearchService` and `Searcher` plugins inside desktop applications such as Fiji. |

## Maintaining `uw-loci/search-image-sc` (Typesense)

`imagej/imagej.github.io` loads its bundled InstantSearch.js client (`assets/js/search.js`) configured against the `imagej.net` Typesense collection on `search.image.sc:8108`.

Key paths in [uw-loci/search-image-sc](https://github.com/uw-loci/search-image-sc):

- `sources/`: Defines the indexed collections (such as `imagej.net`).
- `clients/`: Holds search-only API keys per collection.
- `client/src/app.js` and `client/rebuild.sh`: Builds client search bundles for each entry in `clients/`.
- `server/reindex.sh`: Triggers manual server-side re-indexing.

Server inventories, configurations, and credentials stay private.

## Maintaining `search.imagej.net` (`imagej/search`)

[imagej/search](https://github.com/imagej/search) is a lightweight static frontend deployed via GitHub Pages. Update portal links, search targets, or styling via pull requests to that repository.
