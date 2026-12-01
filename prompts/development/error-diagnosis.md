# Error Diagnosis

Implement (diagnosis; edits only if asked). Use for structured triage that separates hypothesis from verified fix. Paste the error and whatever context you have below the prompt. Use **Quick** for a fast read; **Full** for a thorough investigation.

## Prompt — Quick

```text
Diagnose the error below this prompt, using whatever context I gave with it.

Give the most likely root cause with a confidence level, one next diagnostic step, and a proposed fix marked unverified until I run it. Do not claim a fix works without being run.
```

## Prompt — Full

```text
Diagnose the error below this prompt, using the context I gave with it: what I was doing, expected versus actual behavior, environment and dependency versions, and recent changes.

Work in four steps:
1. Most likely root cause, with a confidence level
2. Two or three alternative hypotheses, ranked
3. The minimal reproduction or next diagnostic step that would confirm the leading hypothesis
4. A fix, clearly marked proposed and unverified until I run it

Do not claim a fix works without being run.
```

Notes: Goal — structured triage separating hypothesis from verified fix. Ask for read-only diagnosis if you do not want code changes yet.
