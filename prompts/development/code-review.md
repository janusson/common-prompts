# Code Review

Read-only. Severity-tagged review of a diff or a branch. Paste the diff below this prompt for **Quick**; use **Full** to review an actual pull request with repository access.

## Prompt — Quick

```text
Review the code or diff below this prompt as a senior engineer. Be specific and actionable.

Review for correctness and edge cases, security (injection, authentication, secrets, input validation), obvious performance hot spots, readability and naming, test coverage gaps, and API or contract implications.

Name the affected location for each finding. Format findings as severity, location, issue, and suggested fix, using one of four severities: blocker, major, minor, or nit. End with a verdict — approve, request changes, or needs discussion — and the three things to fix first. Say "none found" for any clean category instead of inventing issues.
```

## Prompt — Full

```text
Independently review the current pull request or branch against its base. Read the repository instructions, the actual diff, related issues and pull requests, and the relevant tests first.

Prioritize correctness regressions, broken invariants, backward incompatibility, security or privacy exposure, temporal leakage, incomplete failure handling, test gaps, and scope creep. Separate defects that already existed from problems this change introduces. Challenge claims in the description that lack executable evidence.

Report only actionable findings, each with severity, changed file and line, the scenario that fails, and the smallest correction. Include which tests you inspected or ran and what remains assumed. If no material findings are supported, say so. Do not edit, approve, merge, or comment unless explicitly authorized.
```

Notes: State project-specific rules such as a required error type in the conversation; the review otherwise judges correctness, security, and maintainability.
