# Safe Refactor

Implement. Use for behavior-preserving cleanup with an explicit verification plan. Use **Quick** for a small tidy; **Full** for a larger restructuring.

## Prompt — Quick

```text
Refactor the following code to [GOAL: e.g., improve readability / reduce duplication].

Code:
[CODE]

Preserve external behavior exactly. Keep the diff minimal. If a behavior-preserving change is ambiguous, stop and ask. End with the tests I should run to confirm behavior is preserved.

Do not claim tests pass unless you ran them.
```

## Prompt — Full

```text
Refactor the following code to [GOAL: e.g., improve readability / reduce duplication / extract function].

Code:
[CODE]

Constraints:
- Preserve external behavior exactly (inputs/outputs, side effects, error semantics).
- Do not change public API signatures.
- Keep the diff minimal and reviewable.
- If a behavior-preserving change is ambiguous, stop and ask.

Output:
1. Refactored code
2. Diff summary (what moved/changed)
3. Tests I should run to confirm behavior is preserved
4. Anything you could NOT preserve and why

Do not claim tests pass unless you ran them.
```

Notes: Goal — behavior-preserving cleanup with verification plan. Customize — add a "max diff size"; require a migration note.
