# Performance Trace

Read-only. Use for targeted analysis instead of a generic "optimize this". Paste the code and the observed symptoms below the prompt.

## Prompt

```text
Analyze the code below this prompt for the performance problem and symptoms I described with it, including the load or input conditions where they appear.

Report:
- Hot spots or suspicious constructs, with line references
- Complexity and resource implications
- Likely trigger conditions
- Instrumentation that would confirm the diagnosis — propose measurements rather than guessing
- Candidate fixes, each with expected impact and risk

Label unmeasured estimates as estimates.
```

Notes: Goal — targeted analysis with measurement proposals. Name the metric, such as latency p99, memory, or CPU, and the budget in the conversation.
