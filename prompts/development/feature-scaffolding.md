# Feature Scaffolding

Implement. Use to get a convention-aware, reviewable implementation rather than a dump. Describe the feature below the prompt. Use **Quick** for a single bounded change; **Full** when the agent has repo access and time.

## Prompt — Quick

```text
Implement the feature described below this prompt in this repository, following existing conventions. Keep the change minimal; do not refactor unrelated code. Add types where the language supports them. Finish with the commands needed to run and verify the work.

Before editing, restate your understanding in two or three sentences and list the files you will touch. Ask before coding if a requirement is genuinely ambiguous.

Do not claim tests pass unless you ran them.
```

## Prompt — Full

```text
Implement the feature described below this prompt. Infer the language and framework from the repository.

Before writing code:
1. Restate your understanding of the requirement in two or three sentences.
2. List the files you will create or modify, and why.
3. Note your assumptions and any ambiguity, and ask if something is blocking.

Then implement, subject to these constraints:
- Follow existing conventions for naming, structure, and error handling.
- Keep the change minimal; do not refactor unrelated code.
- Add types or interfaces where the language supports them.
- Include a brief usage example in comments or a README snippet.

Afterwards, list how to run and verify the change, plus any coverage gaps.

Do not claim tests pass unless you ran them.
```

Notes: Goal — convention-aware implementation with explicit verification. Add a no-new-dependencies rule, a target directory, or a style guide link when needed.
