# Error Diagnosis

Implement (diagnosis; edits only if asked). Use for structured triage that separates hypothesis from verified fix. Use **Quick** for a fast read; **Full** for a thorough investigation.

## Prompt — Quick

```text
I'm hitting this error:

[ERROR MESSAGE / STACK TRACE]

Context: [WHAT I WAS DOING] / Expected: [EXPECTED] / Actual: [ACTUAL] / Env: [ENV]

Give: (1) most likely root cause with confidence, (2) one next diagnostic step, (3) a proposed fix marked "unverified until run." Do not claim a fix works without me running it.
```

## Prompt — Full

```text
I'm hitting this error:

[ERROR MESSAGE / STACK TRACE]

Context:
- What I was doing: [ACTION]
- Expected vs. actual: [EXPECTED] / [ACTUAL]
- Environment: [LANGUAGE VERSION, OS, DEPS]
- Recent changes: [WHAT CHANGED]

Diagnose:
1. Most likely root cause (with confidence level)
2. 2-3 alternative hypotheses, ranked
3. The minimal reproduction / next diagnostic step to confirm
4. A fix, clearly marked as "proposed, unverified" until I run it

Do not claim a fix works without me running it.
```

Notes: Goal — structured triage separating hypothesis from verified fix. Customize — add "read-only diagnosis only" if you don't want code changes yet.
