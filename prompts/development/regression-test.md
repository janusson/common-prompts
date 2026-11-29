# Regression Test

Implement. Use to lock in a bug with a test that proves the fix.

## Prompt

```text
A bug occurred: [DESCRIPTION / REPRO STEPS].
The fix is: [DESCRIBE FIX OR "not yet known"].

Write a failing test that captures the bug (red), then explain what change would make it pass (green). If the fix is unknown, write the test plus 2-3 candidate fixes.

Code involved:
[CODE]

Constraints: test observable behavior; avoid over-coupling to internals. Do not claim the test fails/passes unless you ran it.
```

Notes: Goal — a regression test that proves the fix. Customize — add environment/setup notes; add flakiness considerations.
