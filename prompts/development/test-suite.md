# Test Suite

Implement. Behavior-focused, maintainable tests. Paste code below this prompt for **Quick**; use **Full** to find and fill a gap in this repository.

## Prompt — Quick

```text
Write tests for the code below this prompt.

Cover the happy path, edge cases, error paths, and boundary values. Follow the test framework and conventions this repository already uses. Keep one assertion focus per test, give tests descriptive names, and avoid shared mutable state. Test observable behavior rather than implementation details. If a case cannot be tested without heavy mocking, mark it and explain why.

Output the tests plus a short note on remaining coverage gaps. Do not claim they pass unless you ran them.
```

## Prompt — Full

```text
Find the most consequential untested behavior or edge case in one well-bounded part of this repository. Check existing tests, issues, and pull requests so the work is not redundant.

Add a deterministic test using synthetic fixtures and no network or private data. Prefer a test that would catch a realistic regression, asserting public behavior or an invariant rather than copying production internals. Do not change production code unless the new test exposes a real defect; if it does, report the defect before expanding scope.

Run the new test and the surrounding suite. Report why the gap matters, the test file and names, the failure it detects, actual verification results, and limitations. No automatic merge or release.
```

Notes: Add a coverage target, a no-mocks rule, or a property-based request to the conversation; the test framework comes from the repository.
