# Release Notes

Read-only by default. Use to draft a changelog from actual changes.

## Prompt

```text
Draft release notes for the changes since the last release or a specified range, using repository history and merged PRs/issues as evidence.

Group changes by user impact: breaking changes, new features, fixes, performance, docs, and internal. Cite commits or PRs that actually exist. Distinguish verified behavior changes from inferred ones.

Do not claim tests passed unless they were run. Do not publish or tag anything. Report the draft, evidence gaps, and the smallest verification needed before release.
```

Notes: Name the tag or range when more than one is possible; the prompt otherwise reads changes since the last release.
