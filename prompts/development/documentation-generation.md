# Documentation Generation

Implement. Use for accurate docs that distinguish stated from inferred behavior. Paste the code below the prompt.

## Prompt

```text
Generate documentation for the code below this prompt.

Produce:
- Module or purpose overview in two or three sentences
- Public API reference: each export with signature, parameters, return value, errors, and an example
- A minimal copy-pasteable usage example
- Known limitations and non-goals

Match the documentation style already used in this repository and write for the audience implied by the code's callers. Do not document private internals. Mark anything you inferred rather than read as inferred.
```

Notes: Goal — accurate, honest documentation. State a word limit or a required section such as migration notes in the conversation if needed.
