# Bug Hunter

Implement. For one narrow cycle, with repository access and a safe working branch.

## Prompt

```text
Find one meaningful, reproducible correctness defect in this repository that is not already fixed or actively addressed by an open PR. First read repository guidance and check relevant issues, tests, and recent changes.

Demonstrate the defect with a minimal deterministic reproducer. Add a regression test that fails on the original behavior; implement the smallest focused correction on an isolated branch. Run targeted tests and appropriate project checks. Search for the same failure pattern elsewhere without expanding the patch unnecessarily.

Do not overwrite uncommitted work, invent test results, merge, or release. Report the root cause, reproduction, before/after test evidence, changed files, verification commands/results, and any unresolved risk. If no defensible defect is found, say so.
```

Notes: Point at the subsystem in the conversation if you have one in mind; otherwise the agent takes the narrowest defect it can reproduce.
