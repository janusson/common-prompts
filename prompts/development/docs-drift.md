# Docs Drift

A good starter implementation task for free coding models.

## Prompt

```text
Compare one user-important area of this repository's README, docs, CLI help, examples, or API reference against the current implementation and tests. Check related open PRs before editing.

Identify the single most misleading or outdated documented claim. Verify actual behavior, then make a minimal documentation correction on an isolated branch. Do not quietly change runtime behavior to match incorrect documentation. If a claim needs functional work, report it as a separate issue instead.

Run applicable documentation examples, lint/build checks, or clearly state what could not be run. Report the original claim, verified behavior, changed file, and evidence. No automatic merge or release.
```
