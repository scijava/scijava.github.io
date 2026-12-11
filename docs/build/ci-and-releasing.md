---
title: CI and Release Scripts
description: How scijava-scripts automates branch checks, GitHub Actions builds, and Maven releases.
---

# CI and release scripts

Shared build, validation, and release scripts live in [scijava/scijava-scripts](https://github.com/scijava/scijava-scripts). Maintainers run `check-branch.sh` and `release-version.sh` locally, while GitHub Actions runs `ci-setup-github-actions.sh` and `ci-build.sh`.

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
    Dev["Local main checkout"] -->|"release-version.sh"| Tag["Git push (HEAD + tag)"]
    Tag -->|"triggers build.yml"| Setup["ci-setup-github-actions.sh"]
    Setup -->|"normalized env"| Build["ci-build.sh"]
    Build -->|"tag with release.properties"| Perf["mvn release:perform"]
    Build -->|"main SNAPSHOT"| Snap["mvn -Pdeploy-to-scijava deploy"]
    Build -->|"PR, fork, NO_DEPLOY"| Check["mvn install javadoc:javadoc"]
```

## What CI does

Every SciJava repository builds on [GitHub Actions](https://docs.github.com/en/actions) with one `.github/workflows/build.yml` workflow. On each push and pull request it:

- **Builds and tests** the code, so new bugs surface early.
- **Deploys `SNAPSHOT` builds** from `main` to `maven.scijava.org`, so downstream projects can test the latest code. See [Maven repositories](maven-and-repos.md).
- **Deploys releases** from release tags to Maven Central or `maven.scijava.org`. See [Release lifecycle](lifecycle.md).

> **Note:** SciJava projects used Jenkins from 2010 to 2019, then Travis CI (with AppVeyor for some Windows builds) until 2021, before moving to GitHub Actions.

## Setting up CI for a repository

1. Host the repository on GitHub, in an organization of the [software stack](../components/stack.md) or your own.
2. Ask a SciJava maintainer on the [forum](https://forum.image.sc/) or in the [SciJava channel](https://imagesc.zulipchat.com/#narrow/channel/327237-SciJava) on Zulip to add the deployment secrets to your organization. Deploying to Maven Central also needs GPG signing secrets.
3. With the secrets in place, run [`github-actionify.sh -f`](https://github.com/scijava/scijava-scripts/blob/main/github-actionify.sh) from a clean working copy of the repository. It adds the workflow and its helper scripts, and commits them.

## Tests that need a display

Tests that open windows fail on CI runners, which have no display. The better fix is a test that runs [headless](https://imagej.net/learn/headless). As a last resort, on a Linux runner, run the build inside a virtual display by changing the build step of `build.yml`:

```yaml
- name: Install xvfb
  run: sudo apt-get install xvfb
- name: Execute the build
  run: xvfb-run --auto-servernum .github/build.sh
```

## Core scripts

| Script | Where it runs | What it does |
|---|---|---|
| `check-branch.sh` | Local workstation | Iterates over commits from merge-base to `HEAD` and runs `mvn clean verify` (or `make test`) on each commit without polluting `~/.m2`. Writes logs under `tmp/`. |
| `ci-setup-github-actions.sh` | GitHub Actions | Exports normalized `BUILD_REPOSITORY`, `BUILD_OS`, `BUILD_BASE_REF`, and `BUILD_HEAD_REF` into `$GITHUB_ENV`. |
| `ci-build.sh` | GitHub Actions (and local test runs) | Generates `~/.m2/settings.xml`, enforces fork/PR deploy guards, runs Maven (and Jupyter notebooks if installed), and summarizes build, Javadoc, and Surefire errors. |
| `release-version.sh` | Local workstation | Validates release readiness, runs `mvn release:prepare`, squashes release commits, attaches `release.properties` to the tag commit, and pushes `HEAD` and the tag. |

See [scijava/scijava-scripts](https://github.com/scijava/scijava-scripts) and `release-version.sh --help` for the complete flag reference.

## What `release-version.sh` checks and commits

Running `release-version.sh [<version>]` performs these steps:

1. **Pre-flight checks:** Verifies writable `origin`, valid [SemVer](versioning.md) bump (`valid-semver-bump.sh`), up-to-date latest `pom-scijava` release on Maven Central (when extending `pom-scijava`), clean working tree on the default branch matching `origin`, HTTPS POM URLs, and up-to-date license headers (`maven-license-plugin`).
2. **Prepare release:** Runs `mvn release:prepare -DpushChanges=false -Dresume=false -Pdeploy-to-scijava` with GPG skipped locally (`-Dgpg.skip=true`).
3. **Clean history:** Squashes Maven's two prepare commits into one signed-off `"Bump to next development cycle"` commit and aborts if `release.properties` or `pom.xml.releaseBackup` leaked into it.
4. **Handoff to CI:** Rewrites SSH `scm.url` to HTTPS inside `release.properties`, amends the release tag commit with `release.properties`, re-points the tag, and pushes `HEAD` and `<tag>` (unless `--skip-push` is passed).

In a multi-module repository, `release-version.sh` releases one module from its directory, or several modules in sequence from the root. See [Multi-module releases](multi-module.md).

## What `ci-build.sh` runs in GitHub Actions

Modern SciJava repositories use a single unified `.github/workflows/build.yml` workflow (replacing the obsolete split `build-main.yml` and `build-pr.yml` setup).

- **Deployment guards:** `ci-build.sh` refuses to deploy when `NO_DEPLOY` is set, when `BUILD_REPOSITORY` does not match `${project.scm.url}` (forks), or on pull requests (`BUILD_BASE_REF` or `BUILD_HEAD_REF` set).
- **Release tags (non-SNAPSHOT):** Requires `release.properties` on the tag commit. Checks `${releaseProfiles}` (defined in [Parent POMs and BOM](parent-poms.md#release-profiles)) and requires `MAVEN_USER` and `MAVEN_PASS` for `deploy-to-scijava`, or `CENTRAL_USER`, `CENTRAL_PASS`, `SIGNING_ASC`, `GPG_KEY_NAME`, and `GPG_PASSPHRASE` for `sonatype-oss-release`. Runs `mvn release:perform`.
- **Legacy OSSRH warning:** Old `OSSRH_USER` and `OSSRH_PASS` secrets are obsolete after Sonatype retired OSSRH Jira. `ci-build.sh` warns if either variable is still set.
- **Main branch `SNAPSHOT`:** Aborts if a stray `release.properties` exists, then runs `mvn -Pdeploy-to-scijava deploy` when `MAVEN_USER` and `MAVEN_PASS` are present.
- **Pull requests and forks:** Runs `mvn install javadoc:javadoc` to verify compilation, unit tests, and Javadoc validity without publishing.
- **Diagnostics:** Prints heuristic error lines (including Javadoc `error:` lines) and failing `target/surefire-reports/*.txt` files at the end of failed logs.

> **Windows build note:** Multi-module `check-branch.sh` and Maven builds take roughly 2 minutes on Linux or macOS compared with 7 to 8 minutes on Windows due to filesystem locking.

For the end-to-end workflow tying branching, releasing, BOM updates, and consumer distribution together, continue to [Release lifecycle](lifecycle.md).
