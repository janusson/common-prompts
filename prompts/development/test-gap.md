# Test Gap

For adding coverage without unnecessary production changes.

## Prompt

```text
Find the most consequential untested behavior or edge case in one well-bounded part of this repository. Check existing tests, issues, and PRs so the work is not redundant.

Add a deterministic test using synthetic fixtures and no network or private data. Prefer tests that detect a realistic regression and assert the public behavior or invariant rather than copying production internals. Do not change production code unless the new test exposes a real defect; if so, report it before expanding scope.

Run the new test and relevant surrounding suite. Report why this gap matters, exact test names/files, what failure the test detects, verification results, and limitations. No automatic merge or release.
```
