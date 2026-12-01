# Regression Test

Implement. Use to lock in a bug with a test that proves the fix. Describe the bug and paste the relevant code below the prompt.

## Prompt

```text
Write the regression test for the bug described below this prompt.

Start with a test that fails on the current behavior, then explain the change that would make it pass. If the fix is not yet known, give the test plus two or three candidate fixes and the evidence that would choose between them.

Constraints: assert observable behavior, and avoid coupling the test to internals that a legitimate fix might change. Say whether the test passes or fails only if you ran it.
```

Notes: Goal — a regression test that proves the fix. Add environment, setup, or flakiness notes where they matter.
