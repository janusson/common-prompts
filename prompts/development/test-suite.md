# Test Suite

Implement. Use for behavior-focused, maintainable tests.

## Prompt

```text
Write tests for the following code.

Code under test:
[CODE]

Requirements:
- Cover: happy path, edge cases, error paths, boundary values.
- Use [TEST FRAMEWORK] conventions already in the repo.
- One assertion focus per test; descriptive names.
- Include setup/teardown if needed; avoid shared mutable state.
- Do not test implementation details; test observable behavior.
- Mark any case you cannot test without mocking [X] and explain.

Output tests only, plus a short "coverage gaps" note. Do not claim they pass unless you ran them.
```

Notes: Goal — behavior-focused tests rather than tautological ones. Customize — add a coverage target; add a "no mocks" rule; request property-based testing.
