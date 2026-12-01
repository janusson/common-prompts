# Action Extraction

Read-only. Use to convert unstructured communication into a trackable work list. Paste the material below the prompt.

## Prompt

```text
From the material below this prompt — meeting notes, an email thread, or a document — extract:
- Decisions made, with who decided if stated
- Action items: owner, task, and due date, marking unknowns as TBD
- Open questions blocking progress
- Risks and blockers mentioned

Include only items actually stated, and do not invent assignments. When an owner or date is missing, say so rather than guessing.
```

Notes: Goal — produce an actionable list without hallucinated assignments. Ask for a decisions-needing-approval bucket, priority tags, or an unassigned-items list.
