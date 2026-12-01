# Performance Scout

Only optimize measurable bottlenecks, not style preferences.

## Prompt

```text
Find one meaningful performance bottleneck in a deterministic, representative workflow. Read existing benchmarks and recent optimization PRs first.

Establish a repeatable baseline including workload size, environment, timing method, and output correctness. Propose the smallest change likely to help. Optimize only if you can compare before/after measurements and show no correctness regression on targeted tests.

Do not trade numerical accuracy, temporal integrity, or maintainability for speculative speed. Report measurements with variability, benchmark commands, diff summary, and limitations. If the evidence does not establish an improvement, do not ship the optimization. No automatic merge or release.
```
