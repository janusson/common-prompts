# Claude Code Guidance — Common Prompts

This repository is a vendor-neutral prompt library, not an application, runtime, framework, or command executor.

## Authoritative Governance

All agents working in this repository must read and adhere to:
- [AGENTS.md](AGENTS.md) — Authoritative governance rules and non-negotiables for library maintenance.
- [README.md](README.md) — Central catalogue and operating principles.

`AGENTS.md` is the primary source of truth. When instructions or documentation appear in tension, follow `AGENTS.md` and report discrepancies rather than silently resolving them.

## Project Structure & Conventions

- **Directory layout**: Markdown prompt files reside in `prompts/<category>/<name>.md` (`development/`, `ideation/`, `knowledge/`, `planning/`, `summarization/`, `writing/`).
- **Prompt file format**:
  - Top-level title `# <Title>` and usage/context note.
  - Either a single `## Prompt` section, or named variants such as `## Prompt — Quick` and `## Prompt — Full`; each section contains its own fenced ```` ```text ```` copyable code block.
  - Prompts must use plain, portable language suitable for any LLM (ChatGPT, Claude, Codex, OpenCode, Hermes, etc.) without assuming tool or filesystem access.
  - Prompts must be paste-and-run: no placeholders or fill-in variables. Input is supplied in the conversation below the prompt; defaults are written into the prompt text.
- **Catalogue synchronization**: Whenever adding, renaming, or removing a prompt, update the corresponding category table in [README.md](README.md).

## Build, Test, & Validation

- **Environment**: Pure Markdown repository. There are no build systems, package managers, compilers, or lockfiles.
- **Validation**:
  - Run the dependency-free catalogue checks with `python3 -m unittest discover -s tests`, which cover catalogue rows, links, anchors, fences, and placeholders.
  - Run additional syntax/link checks only if the relevant tools (e.g. Markdown parsers or linters) are locally installed.
  - Never invent, simulate, or claim execution of tests or linters that did not actually run.
  - Verified executable behavior outranks stale prose. Discrepancies must be surfaced to the user.

## Work Habits & Change Discipline

- **Inspect before implementing**: Check existing branches, Git status, and GitHub issues/PRs before duplicating work or adding prompts.
- **Preserve existing work**: Never discard or overwrite uncommitted changes or user modifications. Distinguish pre-existing work from agent changes.
- **Scope**: Prefer small, discrete, reviewable edits over sweeping reorganizations. Do not split nearly identical prompts into multiple files.
- **Evidence over hypothesis**: State explicitly what has been verified versus what is inferred or proposed.

## Owner-Approval Boundaries

Unless explicitly requested by the repository owner, do **NOT**:
- Merge or close pull requests or issues.
- Publish packages, releases, or release tags.
- Rewrite Git history (rebase/reset published commits) or force-push.
- Delete branches (remote or local), stashes, backups, or tags.
- Discard or revert user modifications.
- Send external communications or contact third parties.
- Spend funds or modify external cloud/infrastructure settings.

Read-only inspection, local scratch work, and temporary verification on isolated branches or worktrees are permitted.
