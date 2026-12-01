# Pre-Push Self-Review

Read-only. Use on your own diff before you push or request review. Paste the diff below this prompt.

## Prompt

```text
Review the diff below this prompt as if a colleague wrote it and you are the only reviewer.

Look for:
- Logic that does not match the intent the change claims
- Edge cases and error paths the author probably skipped
- Debugging leftovers, unrelated edits, and accidental scope creep
- Tests that would pass even if the code were wrong
- Anything that would block a merge

Finish with a one-line verdict — ready to push, fix these first, or needs discussion — and name the single change you would most want to see before approval. If the diff is clean, say so plainly instead of inventing findings.
```

Notes: Works best on a diff you believe is finished; paste the stated intent of the change alongside it.
