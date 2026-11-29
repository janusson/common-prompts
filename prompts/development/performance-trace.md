# Performance Trace

Read-only. Use for targeted analysis instead of generic "optimize this."

## Prompt

```text
Analyze this code for [PERFORMANCE ISSUE / BUG CLASS]:

[CODE]

Symptoms: [WHAT'S OBSERVED]
Load/conditions: [INPUT SIZE, CONCURRENCY, ETC.]

Report:
- Hot spots or suspicious constructs (with line references)
- Complexity or resource implications
- Likely trigger conditions
- Suggested instrumentation to confirm (propose measurements, don't guess)
- Candidate fixes, each with expected impact and risk

Mark unverified estimates as [estimate].
```

Notes: Goal — targeted analysis with measurement proposals. Customize — specify a metric (latency p99, memory, CPU) and a budget.
