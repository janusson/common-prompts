# Action Extraction

Read-only. Use to convert unstructured communication into a trackable work list.

## Prompt

```text
From the following [meeting notes / email thread / document], extract:
- Decisions made (with who decided, if stated)
- Action items: owner, task, due date (mark unknowns as "TBD")
- Open questions blocking progress
- Risks or blockers mentioned

Only include items actually stated; do not invent. If an owner or date is missing, say so rather than guessing.

Input:
[PASTE]
```

Notes: Goal — produce an actionable list without hallucinated assignments. Customize — add a "decisions needing follow-up approval" bucket; add priority tags; request a "no owner" escalation list.
