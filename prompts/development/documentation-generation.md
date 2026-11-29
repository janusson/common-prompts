# Documentation Generation

Implement. Use for accurate docs that distinguish stated vs. inferred behavior.

## Prompt

```text
Generate documentation for the following code.

[CODE]

Produce:
- Module/purpose overview (2-3 sentences)
- Public API reference: each export with signature, params, returns, errors, example
- Usage example (copy-pasteable, minimal)
- Known limitations / non-goals

Style: [STYLE, e.g., JSDoc / Google-style / Markdown]. Audience: [AUDIENCE].
Do not document private internals. Mark anything inferred (not stated in code) as "inferred."
```

Notes: Goal — accurate, honest documentation. Customize — add a "keep under N words" constraint; add a required section like "migration notes."
