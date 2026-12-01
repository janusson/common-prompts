# Performance Optimization

Implement. Use for evidence-based optimization, not premature tuning. Paste the code and any profiling data below the prompt.

## Prompt

```text
Optimize the code below this prompt for the metric and constraints I described with it; if I gave none, target latency first and memory second.

Work in four steps:
1. Identify the dominant cost and the reasoning behind it.
2. Propose the smallest change with the largest expected gain.
3. Show the before-and-after complexity or resource estimate.
4. Flag correctness risks and the checks needed to catch them.

Prefer algorithmic and structural wins over micro-optimization. Label unmeasured estimates as estimates, and do not claim an improvement you did not measure.
```

Notes: Goal — measured, justified optimization. Add a no-algorithmic-change or readability-must-not-regress rule when appropriate.
