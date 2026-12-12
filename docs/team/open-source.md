---
title: Open source
description: Why SciJava is open source software developed in the open, how components are licensed, and further reading on open scientific software.
---

# Open source

SciJava is an open source *project* with an open development *process*, not just an open source *product*. The [Philosophy](philosophy.md#open-source-open-process) page explains the bias. This page explains why it matters for science, and how SciJava components are licensed.

## Why science needs open source

Repeatability is a core principle of the [scientific method](https://en.wikipedia.org/wiki/Scientific_method): others must be able to retest and refine a result. Software now plays a large role in most research, and it is too complex for every research group to rebuild from scratch. Researchers need to read, run, and modify the software behind a result.

Closed source software is a barrier to [open research](https://en.wikipedia.org/wiki/Open_research_computation#Reproducibility_and_open_research_computing). Its algorithms cannot be freely modified, or even verified. Open source code, combined with [reproducible builds](../build/reproducible-builds.md), lets anyone rebuild the exact software behind a published analysis.

## Developing in the open

Anyone can follow where SciJava is heading, and take part:

- **Source code:** public [GitHub repositories](https://github.com/scijava) with complete development history. See the [software stack](../components/stack.md) for the other organizations.
- **Planning:** public [issue trackers](issues-and-milestones.md).
- **Discussion:** public [community channels](../about/index.md#community-channels).
- **Documentation:** this site, which anyone can edit through a pull request.
- **Builds:** public [continuous integration](../build/ci-and-releasing.md) on GitHub Actions.
- **Binaries:** public [Maven repositories](../build/maven-and-repos.md).

## Licenses

Every repository states its license in a `LICENSE.txt` or similar file. Most of the stack uses one of two licenses:

| Projects | License | Type |
|---|---|---|
| SciJava, ImgLib2, SCIFIO, ImageJ2 | [BSD-2-Clause](https://choosealicense.com/licenses/bsd-2-clause/) | Permissive |
| Fiji plugins, TrakEM2 | [GPL](https://choosealicense.com/licenses/gpl-3.0/) | Copyleft |

Some components differ, usually toward more permissive terms. For example, the core of Bio-Formats is BSD-2-Clause while the rest is GPL, and tutorial repositories are often [CC0](https://choosealicense.com/licenses/cc0-1.0/). For a project-by-project summary, including projects of the [SciJava pledge](../index.md#the-scijava-pledge), see [Licensing on imagej.net](https://imagej.net/licensing/).

Before you depend on a library, check that its license is compatible with your own project's. To choose a license for a new project, see [choosealicense.com](https://choosealicense.com/).

## License headers

SciJava components keep a license header at the top of every source file, maintained by the [license-maven-plugin](https://www.mojohaus.org/license-maven-plugin/). Set the header content with POM properties:

```xml
<license.licenseName>bsd_2</license.licenseName>
<license.copyrightOwners>SciJava developers.</license.copyrightOwners>
```

[`pom-scijava-base`](../build/parent-poms.md) requires both properties, and `release-version.sh` refuses to release while any header is out of date. Run `mvn license:update-file-header` to fix them.

## Further reading

- The [Science Code Manifesto](https://web.archive.org/web/20201112032938/http://sciencecodemanifesto.org/), five principles for scientific software.
- [Ten Simple Rules for the Open Development of Scientific Software](https://doi.org/10.1371/journal.pcbi.1002802) (PLOS Computational Biology, 2012).
- [A call for bioimaging software usability](https://doi.org/10.1038/nmeth.2073) (Nature Methods, 2012).
- [Current challenges in open-source bioimage informatics](https://doi.org/10.1038/nmeth.2082) (Nature Methods, 2012).
- [Publish your computer code: it is good enough](https://doi.org/10.1038/467753a) (Nature, 2010).
- [Metadata matters: access to image data in the real world](https://doi.org/10.1083/jcb.201004104) (Journal of Cell Biology, 2010).
- LOCI's [Open Source in Science](https://uw-loci.github.io/oss).
