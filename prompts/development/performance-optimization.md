# Performance Optimization

Implement. Use for evidence-based optimization, not premature tuning.

## Prompt

```text
Optimize this code for [METRIC] under [CONSTRAINT, e.g., memory cap, latency budget].

Code:
[CODE]
Profile/benchmark data (if any): [DATA]

Approach:
1. Identify the dominant cost (with reasoning).
2. Propose the smallest change with the largest expected gain.
3. Show before/after complexity or resource estimate.
4. Flag correctness risks and what to test.

Prefer algorithmic/structural wins over micro-optimization. Mark unverified estimates as [estimate]. Do not claim improvements unless measured.
```

Notes: Goal — measured, justified optimization. Customize — add "no algorithmic change" or "readability must not regress."
