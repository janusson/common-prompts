# Failure-Path Auditor

Find misleading outputs caused by missing information or exceptional conditions.

## Prompt

```text
Trace one high-risk input-to-output path in this repository, focusing on missing values, invalid types, failed I/O, stale caches, empty data, exceptions, and fallback behavior.

Find a case where the program could silently return a plausible but incorrect result. Check for existing fixes or active PRs. Reproduce it deterministically, write a regression test, then make the smallest safe correction on an isolated branch.

Prefer explicit error or unknown states over fabricated defaults. Run targeted tests; report the failure mode, before/after evidence, and exact commands/results. Never claim to have executed a check you did not run; do not merge or release.
```
