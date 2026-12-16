---
title: Working together
description: How SciJava maintainers spend people's attention, handle contributions, track work, and disclose AI assistance.
---

# Working together

These practices put the [philosophy](philosophy.md) into action. They apply to human and AI-assisted work alike.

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
    PR["Contributor pull request"] -->|"review locally"| Fix["Maintainer fixes problems"]
    Fix -->|"push to branch"| CI["CI checks revised branch"]
    CI -->|"green"| Merge["Merge with thanks"]
    PR -->|"needs their decision"| Ask["Ask the contributor"]
```

## Asking for attention

Before doing something that will notify a person, weigh two costs. One is the interruption. The other is what happens if they do not know: someone who cares about this issue might duplicate work, wait for nothing, fork needlessly, or decide the project has moved on without them. Reach out when knowing would change what they do next. Otherwise, let the work speak for itself.

This is a judgment call, made fresh each time. It is not a rule with a list of exceptions.

When you do need someone's attention, ask once. Batch related updates so a person can deal with them in one sitting, rather than spreading them over days.

## Issues are the public plan

GitHub Issues track defects, feature requests, and planned work; see [Issues and milestones](issues-and-milestones.md). They stay public so anyone can see what is known and what is coming. Filing an issue is cheap for others, since only people watching the repository see it.

Keep coordination between people on GitHub. Keep automated chatter off it. Agent reviews, hand-offs, and drafts happen off to the side. They reach GitHub only as commits, or as text a person has read and chosen to post.

## Contributor pull requests

Review locally, fix any problems ourselves, let CI check the revised branch, then merge with a thank-you. Bounce a pull request back only when the fix needs a decision that belongs to the contributor.

- If the contributor allowed edits by maintainers, push fixes to their branch.
- Otherwise, merge locally with fix commits on top and push to `main`. GitHub marks the pull request merged because it contains the contributor's commits.
- Keep the contributor's commits under their name. Make our fixes separate commits.
- To test a pull request's merge result locally: `git fetch origin refs/pull/<number>/merge && git checkout FETCH_HEAD`.

## Our own changes

Commit directly to `main`, or to a topic branch merged with `git merge --no-ff` to keep related commits grouped. A pull request is not required.

### `main` or a topic branch?

Getting changes onto `main` quickly avoids conflicts between long-running branches, puts the change in the next `SNAPSHOT` build for others to test, and leaves fewer branches to keep track of. The choice is a judgment call.

Push directly to `main` when the change is:

- a bug fix you are confident in;
- a small addition that brings no significant maintenance burden;
- to an incubating component (versioned `0.x`), which makes no promise of backward compatibility.

Use a topic branch when the change:

- breaks backward compatibility;
- adds significant new API, which must stay compatible once released;
- is unfinished, or leaves the code worse off in some way for now;
- may be contentious, so others should have a chance to discuss it.

Landing on `main` does not set a change in stone. If a problem turns up, amend or revert it just as quickly.

### Asking for review

When you want another person's review, open a pull request and request it, or point them at the branch. Either works. Choose by the scope of the change and the reviewer's preference.

## Commits and history

- `main` is permanent and stable. Never force-push it.
- Every commit on `main` compiles and passes tests, so `git bisect` keeps working.
- Make each commit one conceptual change. Put context the diff cannot show, such as motivation or rejected approaches, in the message body.
- If you must stop in the middle, commit to a topic branch with a `WIP` subject and push, so no work is lost. Clean it up before merging.
- Prefer merging to rebasing on shared history. Rebase freely on your own topic branches, for example with `git commit --fixup` and `git rebase --autosquash`.

## Disclosing AI assistance

AI is not an author, and AI use is always disclosed. Every commit made with AI assistance says so in its message. The format is up to each developer, whether a trailer such as `Co-Authored-By` or `Assisted-By`, or a plain sentence. The developer who commits the change is responsible for it.

Public text, such as forum replies, issue comments, and release notes, goes out under a person's name, after that person has read it and stands behind it.
