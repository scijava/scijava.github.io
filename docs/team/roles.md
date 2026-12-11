---
title: Roles
description: The team roles SciJava components declare in their POMs, what each role commits to, and how status.scijava.org reports them.
---

# Roles

Every component declares a **team**: the people who take responsibility for it. A role says what someone has pledged to do, not what they are allowed to do. Roles are best-effort commitments, not service-level agreements.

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
    POM["`Component POM
developers, contributors`"] -->|"validated by"| Base["pom-scijava-base"]
    POM -->|"read by"| Team["pombast team"]
    Issues["GitHub issues and PRs"] -->|"read by"| Team
    Team -->|"publishes"| Tab["`status.scijava.org
Team tab`"]

    click Base "../../build/parent-poms/" "Parent POMs and the SciJava BOM"
    click Team "../../build/pombast/" "BOM validation with pombast"
    click Tab "https://status.scijava.org/team" "Team tab on status.scijava.org"
```

## The roles

| Role | Commitment | Counted on the Team tab |
|---|---|---|
| `founder` | Created the project. Implies no current responsibility. | Nothing |
| `lead` | Makes decisions: release timing, scope, and which features go in. | Nothing |
| `developer` | Adds new features and enhancements. | Open `enhancement` issues not marked `unscheduled` |
| `debugger` | Fixes bugs. | Open `bug` issues |
| `reviewer` | Reviews pull requests. | Open pull requests |
| `support` | Answers community questions and issue reports, and keeps the issue tracker organized. | Open issues |
| `maintainer` | Merges pull requests and cuts releases. | Components that need a release |
| Contributor | Listed under `<contributors>` rather than `<developers>`. Contributed to the project. Implies no current responsibility. | Nothing |

People often hold several roles. A component with no one in a role has no one pledged to that work, which tells users what to expect.

## Declaring roles

List the people who hold roles under `<developers>` in the component's `pom.xml`, each with their `<roles>`. List everyone else who contributed under `<contributors>`, optionally with a role such as `founder`.

```xml
<developer>
  <id>jdoe</id>
  <name>Jane Doe</name>
  <url>https://github.com/jdoe</url>
  <roles>
    <role>debugger</role>
    <role>reviewer</role>
    <role>maintainer</role>
  </roles>
</developer>
```

By convention, the `<id>` is the person's GitHub username. [`pom-scijava-base`](../build/parent-poms.md) rejects any role outside the list above, via its `scijava.team.roles` property.

## The Team tab

[`pombast team`](../build/pombast.md) reads the roles from each managed component's released POM and matches them against open issues and pull requests on GitHub. The result is the [Team tab on status.scijava.org](https://status.scijava.org/team): for each person, the work waiting on the roles they hold.

> **See also:** [Governance](governance.md) for who leads each project. [imagej.net](https://imagej.net/contribute/governance#component-status) shows each component's team, with development and support status derived from it, on the component's page.
