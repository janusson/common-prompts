# Refactor Scout

For one small, behavior-preserving structural improvement. Requires repository access and a safe working branch.

## Prompt

```text
Find one small, behavior-preserving refactor that improves clarity, reduces duplication, or removes an accidental complexity in this repository without changing public behavior.

Read repository guidance and existing tests first. Prefer refactors supported by existing tests or add characterization tests before moving code. Keep the change small and reversible.

Do not alter behavior, public APIs, dependencies, or configuration. Run targeted tests and relevant project checks. Report the motivation, before/after structure, changed files, verification results, and any residual risk. If no safe refactor is justified, report NO SAFE CHANGE.
```
