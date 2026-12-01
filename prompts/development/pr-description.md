# PR Description

Write (text generation). Use to draft a reviewer-facing summary of a branch. Paste the diff, or let the agent inspect the branch and its commits.

## Prompt

```text
Draft the pull request description for the change below this prompt, or for the current branch if you can inspect it.

Include:
- The problem this solves, and why now
- What changed, grouped by behavior rather than by file
- How it was verified: exact commands with their actual results, or a plain statement that verification was not run
- Risks, migration notes, and anything deliberately out of scope

Distinguish what you verified from what you assumed. Do not invent test runs, links, or issue references. Keep it short enough to read in a minute, and output Markdown only.
```

Notes: Paste the diff when the agent cannot inspect the branch, and state any checklist the repository requires.
