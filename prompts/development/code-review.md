# Code Review

Read-only (review). Use for consistent, severity-tagged review output.

## Prompt

```text
Review the following code/diff as a senior engineer. Be specific and actionable.

[PASTE]

Review for:
- Correctness and edge cases
- Security (injection, auth, secrets, input validation)
- Performance (obvious hot spots only)
- Readability and naming
- Test coverage gaps
- API/contract implications

Format each finding as: [SEVERITY: blocker/major/minor/nit] location — issue — suggested fix.
End with: "Approve / Request changes / Needs discussion" and the top 3 things to fix first.
Do not invent issues; say "none found" for a category if clean.
```

Notes: Goal — consistent review output with severity. Customize — add project-specific rules (e.g., "must use Result type"); add a max comment count.
