# Code Review

Read-only (review). Use for consistent, severity-tagged review output. Paste the code or diff below the prompt, or point the agent at the change in progress.

## Prompt

```text
Review the code or diff in this conversation — pasted below, attached, or currently in progress — as a senior engineer. Be specific and actionable.

Review for:
- Correctness and edge cases
- Security: injection, authentication, secrets, input validation
- Performance: obvious hot spots only
- Readability and naming
- Test coverage gaps
- API and contract implications

Name the affected location for each finding. Format findings as severity, location, issue, and suggested fix, using one of four severities: blocker, major, minor, or nit. End with a verdict — approve, request changes, or needs discussion — and the three things to fix first. Say "none found" for any clean category instead of inventing issues.
```

Notes: Goal — consistent review output with severity. Add project rules, such as a required error-handling type, or a cap on the comment count.
