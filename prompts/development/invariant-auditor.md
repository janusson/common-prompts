# Invariant Auditor

Read-only by default. Particularly useful for scientific software, portfolio engines, and financial ledgers.

## Prompt

```text
Choose one high-impact mathematical, accounting, scientific, or time-series invariant in this repository and audit its actual implementation across callers and tests.

Define the invariant precisely, including units, assumptions, domains, and boundary cases. Construct independent, hand-calculated or analytically derived synthetic examples; check whether the implementation satisfies them. Include missing-data, zero/negative, temporal, and identity-boundary cases when relevant.

Do not confuse tests that mirror implementation assumptions with independent proof. Do not modify production code. Report confirmed violations and uncertainty with file/line references, exact reproduction steps, a minimal test proposal, and the smallest safe follow-up. If the invariant holds for tested cases, say that instead of inventing a bug.
```

Notes: Name the invariant or the module that owns it, and give units and domains in the conversation; the audit checks them independently of the tests.
