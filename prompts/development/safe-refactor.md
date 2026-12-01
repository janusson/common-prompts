# Safe Refactor

Implement. Use for behavior-preserving cleanup with an explicit verification plan. Paste the code below the prompt. Use **Quick** for a small tidy; **Full** for a larger restructuring.

## Prompt — Quick

```text
Refactor the code below this prompt to improve readability or reduce duplication, preserving external behavior exactly. Keep the diff minimal. If a behavior-preserving change turns out to be ambiguous, stop and ask. Finish with the tests I should run to confirm behavior is unchanged.

Do not claim tests pass unless you ran them.
```

## Prompt — Full

```text
Refactor the code below this prompt to improve readability, reduce duplication, or extract a function, preserving external behavior exactly.

Constraints:
- Preserve external behavior: inputs, outputs, side effects, and error semantics.
- Do not change public API signatures.
- Keep the diff minimal and reviewable.
- Stop and ask if a behavior-preserving change is ambiguous.

Deliver four things:
1. The refactored code
2. A diff summary of what moved and what changed
3. The tests I should run to confirm behavior is preserved
4. Anything you could not preserve, and why

Do not claim tests pass unless you ran them.
```

Notes: Goal — behavior-preserving cleanup with a verification plan. Add a maximum diff size or a required migration note when needed.
