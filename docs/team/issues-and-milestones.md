---
title: Issues and milestones
description: How SciJava projects use GitHub issues, labels, and milestones to plan work, and where that practice is headed.
---

# Issues and milestones

SciJava projects track defects, feature requests, and planned work in [GitHub Issues](https://docs.github.com/en/issues). Issues are public, so anyone can see what is known and what is planned. See [Working together](working-together.md#issues-are-the-public-plan).

> **Note:** The milestone conventions below are aspirational. They are used only sporadically, because maintaining milestones by hand across many repositories is too much bureaucracy. This page is the starting point for a revised policy, likely with agents doing the bookkeeping. Until then, treat it as guidance, not rules.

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
    New["New issue (no milestone)"] -->|"someone will work on it"| Active["Assignee + near-term milestone"]
    New -->|"no one can make time"| Unsched["unscheduled milestone"]
    Active -->|"closed"| Release["Release milestone"]
```

## Who issues serve

| Audience | Needs | How |
|---|---|---|
| Users | To see what is already reported | Search open issues, across repositories at [search.imagej.net](../infrastructure/search.md). |
| Users | To follow issues they care about | Subscribe to individual issues. |
| Users | To see what a release fixed | Browse the issues in that release's milestone. |
| Developers | To track their own tasks | Filter by assignee. |
| Developers | To find something to work on | Browse the `help wanted` label or unassigned issues. |
| Maintainers | To see what needs attention | Browse issues without a milestone. |
| Maintainers | To set aside inactive issues without closing them | Use the `unscheduled` milestone. |
| Maintainers | To plan and report progress | Use future and completed milestones. |

Discuss implementation details on the pull request, not the issue.

## Conventions

**Milestones:**

- Short-term active development uses milestones named `m1`, `m2`, and so on. They have no due date, never close, and contain only open issues.
- When an issue is closed, move it to the milestone matching the release that contains the fix.
- Planned breaking changes go in milestones named for the [SemVer](../libraries/versioning.md) version that will carry them.
- Every repository has an `unscheduled` milestone for issues the maintainers cannot make time for.

**Issues:**

- Use the standard GitHub labels. Repositories with several subsystems may add orange `component:<name>` labels.
- Every issue belongs to a milestone, using `unscheduled` for inactive ones.
- Assign yourself to an issue you are working on. Issues in near-term milestones have an assignee.

New issues arrive with no assignee and no milestone. A maintainer either assigns them to someone who will do the work, or moves them to `unscheduled`. Closed issues end up in milestones matching each release, so anyone can browse what changed.

Milestones and releases need not match one to one. A bug-fix release, or even one with small features, may not need its own milestone. Good milestones read like a good Git history: informative without being verbose.

## Citable code

Reproducible software also needs to be citable. Archive releases on [Zenodo](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) to give each one a DOI that researchers can cite.
