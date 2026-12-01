# Assumption Surfacing

Read-only. Use before committing to a decision or plan to expose hidden dependencies. Describe the decision below the prompt.

## Prompt

```text
Before I commit to the decision or plan described below this prompt, list the hidden assumptions it depends on, grouped as:
- Assumptions about users and customers
- Assumptions about technology and systems
- Assumptions about market and competition
- Assumptions about my own capacity and resources

For each assumption, say whether it is verifiable now, testable cheaply, or untestable without committing, and how to validate it. End with the three assumptions that would most change the decision if they turned out wrong.

Do not present assumptions as facts. Label everything you inferred as inferred.
```

Notes: Goal — reduce blind spots before irreversible commitments. Ask for a what-would-change-my-mind section, a confidence score per assumption, or a single domain only.
