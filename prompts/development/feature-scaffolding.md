# Feature Scaffolding

Implement. Use to get a convention-aware, reviewable implementation rather than a dump. Use **Quick** for a single bounded change; **Full** when the agent has repo access and time.

## Prompt — Quick

```text
Implement [FEATURE] in this repository. Follow existing conventions. Keep changes minimal; don't refactor unrelated code. Add types where the language supports them. End with the commands to run/verify.

Before editing, state your understanding in 2-3 sentences and list files you'll touch. If a requirement is ambiguous, ask before coding.

Do not claim tests pass unless you ran them.
```

## Prompt — Full

```text
Implement [FEATURE] in [LANGUAGE/FRAMEWORK] (infer from repo if omitted).

Before writing code:
1. State your understanding of the requirement in 2-3 sentences.
2. List the files you'll create/modify and why.
3. Note any assumptions or ambiguities; ask if blocking.

Then implement. Constraints:
- Follow existing project conventions (naming, structure, error handling).
- Keep changes minimal; don't refactor unrelated code.
- Add types/interfaces where the language supports them.
- Include a brief usage example in comments or a README snippet.

After: list how to run/verify it (commands) and any coverage gaps.

Do not claim tests pass unless you ran them.
```

Notes: Goal — convention-aware implementation with explicit verification. Customize — add a "no new dependencies" rule; add a target directory; link a style guide.
