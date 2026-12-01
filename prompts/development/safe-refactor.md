# Safe Refactor

Implement. Behavior-preserving cleanup with an explicit verification plan. Paste code below this prompt for **Quick**; use **Full** to make one improvement in this repository.

## Prompt — Quick

```text
Refactor the code below this prompt to improve readability or reduce duplication, preserving external behavior exactly. Keep the diff minimal, and stop and ask if a behavior-preserving change turns out to be ambiguous. Finish with the tests I should run to confirm behavior is unchanged.

Do not claim tests pass unless you ran them.
```

## Prompt — Full

```text
Find one small, behavior-preserving refactor in this repository that improves clarity, reduces duplication, or removes accidental complexity without changing public behavior.

Read repository guidance and existing tests first. Prefer a refactor that existing tests already cover; if coverage is thin, add characterization tests before moving code. Keep the change small and reversible.

Do not alter behavior, public APIs, dependencies, or configuration. Run targeted tests and the project's own checks. Report the motivation, the before-and-after structure, changed files, actual verification results, and residual risk. If no safe refactor is justified, report NO SAFE CHANGE.
```

Notes: For **Full**, name the module if you already know which one needs the cleanup.
