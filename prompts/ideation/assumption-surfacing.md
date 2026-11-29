# Assumption Surfacing

Read-only. Use before committing to a decision or plan to expose hidden dependencies.

## Prompt

```text
I'm considering [DECISION OR PLAN]. Before I commit, list the hidden assumptions it depends on, grouped as:
- Assumptions about users/customers
- Assumptions about technology/systems
- Assumptions about market/competition
- Assumptions about my own capabilities/resources

For each, mark it as (a) verifiable now, (b) testable cheaply, or (c) untestable without commitment, and suggest how to validate it. End with the 3 assumptions that, if wrong, would most change the decision.

Do not present assumptions as facts. Mark anything inferred as [inference].
```

Notes: Goal — reduce blind spots before irreversible commitments. Customize — add a "what would change my mind" section; add a confidence score per assumption; narrow to one domain (e.g., only technical assumptions).
