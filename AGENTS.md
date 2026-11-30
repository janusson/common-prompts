# Instructions for agents maintaining Common Prompts

This repository is a **prompt library**, not an agent runtime, command executor, or framework.

## Non-negotiables

1. Preserve human-authored intent. Keep the core action clear and immediately copyable.
2. Each prompt file must contain either a single `## Prompt` section with a fenced
`text` code block, or named variants such as `## Prompt — Quick` and
`## Prompt — Full`, each with its own fenced `text` block. Either form is
acceptable; do not restructure existing files merely to switch between them.
3. Use ordinary language that works across ChatGPT, Claude, Codex, Delta, OpenCode, Hermes, and other agents. Avoid unnecessary brand/model assumptions.
4. Do not imply a prompt grants access to GitHub, tools, the filesystem, or prior chats. Instructions must be conditional on actual capability.
5. Distinguish verified work from hypotheses and prevent agents from inventing test runs, source citations, timestamps, commits, or completed actions.
6. For coding autonomy: inspect existing PRs/issues, preserve uncommitted changes,
prefer isolated branches/worktrees, require relevant verification, and never
merge/release automatically. Authority may come from the current task, standing
repository governance, or an explicitly delegated maintenance policy. Within that
authority, agents may commit verified, bounded improvements to isolated branches
and create or update draft PRs without asking again for each step. Merging,
releasing, publishing, and destructive operations are outside default delegated
authority. Never present unverified work as verified or integration-ready.
7. Do not add secrets, proprietary code, user data, private logs, or project-specific private settings.
8. Keep the README catalogue accurate. Avoid splitting nearly identical prompts into many files.

## Change checklist

- Is the task and expected output unambiguous?
- Is the content inside a standalone copyable code fence?
- Are destructive/risky actions appropriately bounded?
- Can a model without tools report inability rather than falsely claiming execution?
- Is the new entry genuinely different from existing prompts?
- Does the README link to it correctly?

No scripts, external packages, generated lockfiles, or CI infrastructure are required to maintain this library. Use simple markdown validation if available, but never claim checks were executed unless they were.
