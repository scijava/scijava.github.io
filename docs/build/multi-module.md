---
title: Multi-Module Releases
description: How to release individually versioned modules of a multi-module repository such as scijava/scijava.
---

# Multi-module releases

Most SciJava components live in their own single-module repository; see [Software stack](../components/stack.md#one-repository-per-component). A few repositories, such as [scijava/scijava](https://github.com/scijava/scijava) and [scijava/scripting](https://github.com/scijava/scripting), hold many modules in one Maven build. Each module still has its own version and its own release cycle. `release-version.sh` from [scijava/scijava-scripts](https://github.com/scijava/scijava-scripts) releases these modules one at a time, or as a sequence in dependency order.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 32
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    Main["Clean main checkout"] -->|"module=version"| Pin["Pin sibling SNAPSHOTs"]
    Pin -->|"release:prepare"| Tag["Tag artifactId-version"]
    Tag -->|"push tag"| CI["CI release:perform"]
    CI -->|"deploy"| Central["Maven Central"]
    Central -->|"next module"| Pin
    Central -->|"all done"| Push["Push main"]
```

## Repository layout

- The root `pom.xml` is an aggregator that lists each module in `<modules>`.
- Each module has its own `<version>`. Versions differ between modules and follow [SemVer](versioning.md) independently.
- A module that depends on a sibling sets the sibling's version through a property, such as `<scijava-types.version>1.0.2-SNAPSHOT</scijava-types.version>`, and refers to it as `${scijava-types.version}`.
- On `main`, sibling dependencies point at `-SNAPSHOT` versions, so the whole repository builds together.
- Each release tag is named `<artifactId>-<version>`, such as `scijava-types-1.0.1`.

## Releasing one module

Run the script from the module's directory:

```bash
cd scijava-types
release-version.sh 1.0.2
```

The script detects that the module belongs to a multi-module repository and does the following:

1. **Checks siblings:** For each `-SNAPSHOT` sibling dependency, it finds the sibling's latest release tag. It stops if the sibling has no release, or if the sibling's code changed since that release. Release the sibling first, or pass `--skip-version-check` if you are sure.
2. **Pins siblings:** It sets each sibling property to the sibling's latest release, because Maven refuses to release with `-SNAPSHOT` dependencies. The pin exists only in the release commit.
3. **Releases:** It runs `mvn release:prepare` and tags the release as for a single-module repository; see [CI and release scripts](ci-and-releasing.md#what-release-versionsh-checks-and-commits).
4. **Restores and bumps:** It restores the module's sibling properties to `-SNAPSHOT`. It updates sibling modules that depend on this module to its new development version. It records both in one `Bump <artifactId> to next development cycle` commit.

The tag commit carries `release.properties` in the module's directory. `ci-build.sh` finds it there, changes into that module, and runs `mvn release:perform` for that module only.

## Releasing several modules in sequence

Run the script from anywhere in the repository with one `<module>=<version>` argument per module:

```bash
release-version.sh scijava-types=1.0.2 scijava-ops-api=1.0.2 scijava-ops-engine=1.1.0
```

Each `<module>` is a module directory relative to the repository root. Use `.` for the root aggregator project. List modules in dependency order: a module must come after the siblings it depends on, so that it can pin them to their new releases.

For each module in turn, the script:

1. Releases the module as described above and pushes its tag.
2. Installs the module's next `-SNAPSHOT` locally, so later modules in the sequence can resolve it.
3. Waits for the tag's GitHub Actions run to succeed, using the `gh` command.
4. Waits until the release appears on Maven Central.
5. Waits `--delay` seconds (default 600) before starting the next module, to spare Maven Central.

The development bump commits stay local until every module succeeds. The script then pushes `main` once. With `--skip-push`, tags are still pushed but `main` is not.

If Maven Central throttles a CI deployment (HTTP 429), the script reruns the failed job after `--retry-delay` seconds (default 1800), up to `--max-retries` times (default 2).

> **Note:** A sequence of many modules can take hours. Run it in a terminal session that survives disconnects, such as `tmux` or `screen`.

### Resuming after a failure

Fix the problem, then run the same command again. The script skips modules whose tags already exist on the remote, pushes tags that exist only locally, and continues with the rest.

`--tag` and `--dev-version` apply to single-module releases only. The script rejects them in a sequence.

## After the release

Bump each released module's `<artifactId>.version` property in [scijava/pom-scijava](https://github.com/scijava/pom-scijava), as for any component; see [Release lifecycle](lifecycle.md#phase-4-managed-in-pom-scijava). Each module is a separate managed artifact with its own version property.

See `release-version.sh --help` for all options.
