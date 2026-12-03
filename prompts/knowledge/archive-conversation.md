# Archive Conversation to Markdown

Read-only. Make a durable, Obsidian-ready Markdown record of the conversation the agent can actually see. **Compact** for low-cost models, **Detailed** for complex technical sessions. A knowledge-capture prompt, not an instruction to access chat history the agent cannot reach.

## Prompt — Compact

```text
Archive the conversation available to you as a concise Obsidian Markdown note with YAML frontmatter (`title`, `created`, `type: session`, `source`, `tags`), relevant [[wikilinks]], and sections for Summary, Completed Work, Decisions & Rationale, Findings, Open Issues & Next Actions, References, and Agent Handoff.

Preserve technical details, PRs, tests, decisions, evidence, and provenance. Clearly distinguish verified actions from plans, claims, and suggestions. Use the actual platform/source and date only if known; otherwise use `unknown`/`null`, never invented metadata. Do not imply you can see earlier messages that are unavailable.

No filler or repeated discussion. Aim for 300–500 words. Output only the complete Markdown note, without surrounding commentary.
```

## Prompt — Detailed

````text
Summarize the entire conversation available to you as a durable, self-contained Obsidian Markdown session note for my knowledge archive.

Use this structure:

```yaml
---
title: "YYYY-MM-DD — Session Topic"
created: "YYYY-MM-DD HH:mm"
type: session
source: platform-or-model
tags: [foundry, relevant-project, relevant-topic]
---
```

# Session Topic

**Summary:** 2–4 sentences describing the purpose and outcome.

## Work Completed

Only actions actually performed, including important technical details, files, PRs, commits, tests, and results.

## Decisions & Reasoning

Key decisions, alternatives considered, and the reasons for choosing them.

## Findings

Reusable insights, problems, limitations, and evidence.

## Open Issues & Next Steps

Unfinished work and actionable `- [ ]` checklists.

## References

Real URLs, files, commits, issue/PR identifiers, and useful [[Obsidian wikilinks]].

## Agent Handoff

The minimum verified context another AI needs to continue.

RULES
- Preserve decisions, evidence, technical identifiers, and unfinished work.
- Distinguish verified results, user-reported outcomes, assumptions, and proposals.
- Never invent links, timestamps, commands, completed actions, or unobserved earlier messages.
- If the platform/source is unknown, set `source: unknown`; if a creation timestamp cannot be established, use `created: null` and omit fabricated date prefixes.
- Keep to 300–700 words unless the complexity genuinely requires more.
- Omit small talk, repetition, and irrelevant details.
- Output only the complete Markdown note in one Markdown code block.
````

### Portability note

The original prompt used `source: claude`; this version infers the **actual** source instead, so the same prompt works across ChatGPT, Claude, Codex, Delta, and other agents. For a Claude-only note, set `source: claude` explicitly if you prefer.

Notes: Use **Compact** for low-cost models and **Detailed** for technical sessions worth keeping in full.
