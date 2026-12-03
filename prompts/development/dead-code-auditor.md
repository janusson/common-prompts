# Dead Code Auditor

Read-only by default. Use before cleanup to avoid deleting live code.

## Prompt

```text
Identify genuinely unused code in one well-bounded part of this repository, including functions, classes, exports, configuration, and feature flags.

Verify usage across the whole repository and any documented public API or extension points. Account for dynamic usage, reflection, tests, generated code, and entry-point registration. Do not treat "no static reference" as proof without checking these paths.

Do not delete anything. Report candidates with file/line, evidence of non-use, confidence level, and the exact verification needed before removal. Separate safe-to-remove items from uncertain ones. If usage cannot be determined, say so.
```

Notes: Name the package or module to scan. Dynamic usage, reflection, and entry-point registration are checked before anything is called dead.
