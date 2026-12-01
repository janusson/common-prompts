# Explain This Code

Read-only. Use to get oriented in unfamiliar code before changing it. Paste the code below this prompt.

## Prompt

```text
Explain the code below this prompt to someone seeing this codebase for the first time.

Cover:
- What problem it solves, in two or three sentences
- Its inputs, outputs, and main data flow
- External state it depends on: files, network, database, clock, randomness, configuration
- Invariants it maintains and assumptions it makes about its callers
- Failure behavior: what raises, what is swallowed, and what a caller can observe
- Anything surprising, non-obvious, or fragile

Quote the line numbers you rely on. Mark anything you inferred as inferred, and list the questions I would need to answer to be sure.
```

Notes: Say what you intend to change, if you already know, and the explanation will foreground the parts that matter for that change.
