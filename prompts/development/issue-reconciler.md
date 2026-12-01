# Issue Reconciler

Read-only. A low-cost reconciliation pass, useful before parallel agent work.

## Prompt

```text
Reconcile this repository's open issues against current main, open PRs, recently merged PRs, and available tests. Identify issues that are resolved but still open, partially addressed, duplicates, stale, actively owned, blocked, or genuinely unclaimed.

For each finding, cite the exact issue/PR/commit and supporting file or test evidence. Do not assume a PR implements its claims without checking when code access exists.

Return a short prioritized table: issue, evidence, current status, recommended action. Highlight the highest-value unclaimed and verifiable next task. Read-only: do not modify code, close issues, or comment on GitHub unless explicitly requested. Distinguish unverified hypotheses from confirmed findings.
```

Notes: Works best with issue access. Without it the agent reports what it could not check rather than guessing.
