# Review Comments To Plan

Read-only. Use to turn scattered review feedback into one ordered fix list. Paste the review comments and, ideally, the diff below this prompt.

## Prompt

```text
Collapse the review comments below this prompt into a single ordered plan for the author.

Group comments that describe the same underlying change, and say plainly when two comments conflict. Order the work so that blocking correctness fixes come first, then interface changes, then polish that could reasonably be postponed or declined.

For each item, give the files or lines it touches, the change it asks for, and the reviewer's reason where one was stated. Name anything you would decline, with the argument for declining it.

Do not invent comments or authors, and do not mark anything as done. If a comment is ambiguous, quote it and ask rather than guessing.
```

Notes: Include the diff when the comments reference lines; without it, relate each item to the hunk you were given.
