# Agent Handoff

Read-only. Use when switching models, tools, sessions, or providers.

## Prompt

```text
Create a concise, self-contained handoff for another AI agent continuing this task. Include:
- Goal and current scope
- What was actually completed (files, commits/PRs, commands, verified results)
- Relevant decisions and their rationale
- Known constraints and safety boundaries
- Outstanding blockers, risks, and unresolved questions
- Next 1–3 concrete actions, with acceptance criteria
- Source links or paths needed to verify your claims

Separate observed facts from user-reported statements, assumptions, and proposed work. Do not infer unseen work or invent test runs, files, timestamps, or tool access. Prefer 200–400 words and write plain portable Markdown.
```

Notes: Ask for a shorter note when the next agent has a tight context budget; the prompt targets 200–400 words.
