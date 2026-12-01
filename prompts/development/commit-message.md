# Commit Message

Write (text generation). Use to turn a diff into a message a reviewer can follow. Paste the diff below this prompt, or ask the agent to read the staged changes.

## Prompt

```text
Write the commit message for the change below this prompt, or for the staged changes if you can read them.

Format: a subject in the imperative mood of seventy-two characters or fewer, a blank line, then a short body. The body explains why the change was made, what behavior changes for users, and what a reviewer needs to test it.

Use only what the change shows. Do not claim tests were run, cite issue numbers you did not see, or describe work the diff does not contain.

Return the message in a single fenced block, plus one alternative subject line if the first is weak.
```

Notes: Paste the diff when the agent cannot read staged changes, and name any repository convention the subject must follow.
