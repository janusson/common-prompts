# Concurrency Auditor

Read-only by default. Useful for services, caches, queues, and shared state.

## Prompt

```text
Audit one concurrency-sensitive area of this repository for race conditions, deadlocks, lost updates, ordering assumptions, and unsafe shared mutable state.

Identify shared state, synchronization primitives, async boundaries, and reentrancy points. Construct plausible interleavings or load scenarios that expose a defect. Prefer concrete failure modes over theoretical concerns.

Do not modify production code. Report confirmed or highly likely issues with file/line references, triggering interleaving, impact, and the smallest safe remediation. Distinguish verified findings from hypotheses. If behavior appears safe, state the reasoning.
```

Notes: Name the service, cache, or queue to audit; the prompt covers one bounded area per run.
