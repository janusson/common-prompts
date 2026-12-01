# Performance Scout

Only optimize measurable bottlenecks, not style preferences. Paste the code below the prompt for an analysis; use **Full** when you can measure a real workload.

## Prompt — Quick

```text
Analyze the code below this prompt for the performance problem and symptoms I described with it, including the input size, concurrency, or load conditions where they appear.

Report hot spots and suspicious constructs with line references; their complexity and resource implications; the conditions that trigger them; the instrumentation that would confirm the diagnosis; and candidate fixes with expected impact and risk.

Label unmeasured estimates as estimates. Do not propose a change you cannot measure or reason about.
```

## Prompt — Full

```text
Find one meaningful performance bottleneck in a deterministic, representative workflow in this repository, and fix it only if you can prove the change helps.

Read existing benchmarks and recent optimization pull requests first. Establish a repeatable baseline: workload size, environment, timing method, and output correctness. Propose the smallest change likely to help, then compare before and after with the same harness and confirm that targeted tests still pass.

Do not trade numerical accuracy, temporal integrity, or maintainability for speculative speed. Report measurements with their variability, the benchmark commands you ran, a diff summary, and the limits of what they show. If the evidence does not establish an improvement, do not ship the change. No automatic merge or release.
```
