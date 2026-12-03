# Next Best Action

Read-only. A task selector for daily project work, especially when attention or inference budget is limited.

## Prompt

```text
Review the current project state using the context and tools actually available. Consider active work, blockers, recent changes, open issues, and expected impact. Identify the single highest-value next action that is not already underway or completed.

Briefly compare up to three candidates on impact, urgency, risk, effort, and how easily success can be verified. Recommend one bounded task with an acceptance criterion and an agent-ready execution prompt (under 150 words).

Do not fabricate fresh project state, claim inaccessible repositories were checked, or begin implementation. Explicitly flag missing context and say when doing nothing is the sensible choice.
```

Notes: Give it the project state you actually have; the prompt reports missing context rather than guessing.
