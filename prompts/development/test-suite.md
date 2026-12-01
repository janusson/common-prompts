# Test Suite

Implement. Use for behavior-focused, maintainable tests. Paste the code under test below the prompt.

## Prompt

```text
Write tests for the code below this prompt.

Cover the happy path, edge cases, error paths, and boundary values. Follow the test framework and conventions this repository already uses. Keep one assertion focus per test, give tests descriptive names, and avoid shared mutable state. Test observable behavior rather than implementation details. If a case cannot be tested without heavy mocking, mark it and explain why.

Output the tests plus a short note on remaining coverage gaps. Do not claim they pass unless you ran them.
```

Notes: Goal — behavior-focused tests rather than tautological ones. Add a coverage target, a no-mocks rule, or a request for property-based testing.
