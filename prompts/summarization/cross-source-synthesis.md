# Cross-Source Synthesis

Read-only. Use to merge overlapping inputs without flattening real disagreement.

## Prompt

```text
I have notes from [N] sources on [TOPIC]. Synthesize them into a single coherent view.

Sources:
[SOURCE 1 NAME]: [CONTENT]
[SOURCE 2 NAME]: [CONTENT]
...

Output:
- Areas of agreement across sources
- Points of disagreement or tension (with which source holds which view)
- Gaps: questions none of the sources answer
- A 3-5 sentence integrated conclusion
- The claims most worth verifying

Do not add facts not present in the sources. Mark inferences as [inference].
```

Notes: Goal — preserve disagreement while producing one usable view. Customize — add source credibility weights; ask for "consensus vs. minority" framing; add a "what would settle this" section.
