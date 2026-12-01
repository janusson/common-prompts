# Worked examples

Every prompt in this library is pasted unedited. When a prompt needs material to work on, that material goes in the same message, below the prompt — never inside it.

The answers below are abridged illustrations of the shape to expect. They are not transcripts of a recorded model run, and the timings, versions, and results a real agent reports depend on your repository.

## Reviewing a diff before pushing

Prompt, copied from [Pre-Push Self-Review](prompts/development/self-review.md):

````text
Review the diff below this prompt as if a colleague wrote it and you are the only reviewer.

Look for:
- Logic that does not match the intent the change claims
- Edge cases and error paths the author probably skipped
- Debugging leftovers, unrelated edits, and accidental scope creep
- Tests that would pass even if the code were wrong
- Anything that would block a merge

Finish with a one-line verdict — ready to push, fix these first, or needs discussion — and name the single change you would most want to see before approval. If the diff is clean, say so plainly instead of inventing findings.
````

The same message continues with the diff:

````diff
@@ -41,7 +41,9 @@ def total(items, tax_rate):
-    return sum(item.price for item in items)
+    rate = tax_rate or 0.0
+    return sum(item.price for item in items) * (1 + rate)
````

An abridged answer:

```text
major — src/pricing.py:41 — `tax_rate or 0.0` turns an explicit None into zero tax,
so a caller that forgets the argument under-charges instead of failing. The `or`
also treats a legitimate 0.0 the same as a missing value, which hides the mistake.
Fix: keep the argument required, and fail loudly when it is None.

nit — src/pricing.py:42 — the unit of `rate` is unstated. A caller passing 8 meaning
8% now pays 9x. Name the parameter `tax_fraction` or document the scale.

none found: concurrency, secrets.

verdict: fix these first — make `tax_rate` required before anything else lands.
```

## Diagnosing an error

Prompt, copied from [Error Diagnosis](prompts/development/error-diagnosis.md), **Quick** variant:

````text
Diagnose the error below this prompt, using whatever context I gave with it.

Give the most likely root cause with a confidence level, one next diagnostic step, and a proposed fix marked unverified until I run it. Do not claim a fix works without being run.
````

The same message continues with the trace and one line of context:

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
  File "report.py", line 88, in build_totals
    totals[row] += quantities[row]
```

An abridged answer:

```text
Most likely cause (medium confidence): `quantities` is a defaultdict-like structure
whose missing keys yield None, or `totals` starts as None for rows first seen here.
The `+=` then raises before any value is stored.

Next step: run `print(type(totals), type(quantities[row]))` on the failing row, or
open the two lines where each is constructed. That distinguishes a None default from
a missing key in one run.

Proposed fix, unverified until you run it: give both mappings an explicit numeric
default at construction, then assert the sum of `totals` equals the sum of input
quantities in a test. I have not executed anything here.
```

## A prompt that needs no input

Some prompts act on the repository or conversation itself. [Issue Reconciler](prompts/development/issue-reconciler.md) takes no pasted material at all: copy it, give the agent repository access if it has any, and it reports which open issues are stale, duplicated, or already resolved. If the agent has no access, it says so instead of guessing.
