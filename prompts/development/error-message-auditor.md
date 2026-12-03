# Error Message Auditor

Read-only by default. Use to improve diagnostics without changing behavior.

## Prompt

```text
Audit user-facing and developer-facing error messages in one well-bounded area of this repository for accuracy, actionability, and leakage.

Check that messages describe the actual failure, identify the relevant input or operation, avoid exposing secrets or internals, and suggest a concrete next step where possible. Prefer fixes that improve diagnostics without changing control flow or public APIs.

Do not modify production code. Report the weakest messages with file/line, current text, problem, suggested replacement, and any compatibility considerations. If messages are already adequate, say so.
```

Notes: Point at the module whose messages matter; the audit reports replacements without touching control flow.
