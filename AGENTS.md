# Instructions for agents maintaining Common Prompts

This repository is a **prompt library**, not an agent runtime, command executor, or framework.

## Non-negotiables

1. Preserve human-authored intent. Keep the core action clear and immediately copyable.
2. Each prompt file must contain either a single `## Prompt` section with a fenced
`text` code block, or named variants such as `## Prompt — Quick` and
`## Prompt — Full`, each with its own fenced `text` block. Either form is
acceptable; do not restructure existing files merely to switch between them.
3. Each prompt must work exactly as pasted. No fill-in placeholders, brackets, or
variables: never `[TOPIC]`, `<NAME>`, or "N ideas". Point at context supplied in
the conversation instead — "the code below this prompt", "this repository",
"the goal described below" — and bake a sensible default into the sentence when
a count, format, or tone matters. Keep tasks bite-sized and finishable in one
run.
4. Use ordinary language that works across ChatGPT, Claude, Codex, Delta, OpenCode, Hermes, and other agents. Avoid unnecessary brand/model assumptions.
5. Do not imply a prompt grants access to GitHub, tools, the filesystem, or prior chats. Instructions must be conditional on actual capability.
6. Distinguish verified work from hypotheses and prevent agents from inventing test runs, source citations, timestamps, commits, or completed actions.
7. For coding autonomy: inspect existing PRs/issues, preserve uncommitted changes,
prefer isolated branches/worktrees, require relevant verification, and never
merge/release automatically. Authority may come from the current task, standing
repository governance, or an explicitly delegated maintenance policy. Within that
authority, agents may commit verified, bounded improvements to isolated branches
and create or update draft PRs without asking again for each step. Merging,
releasing, publishing, and destructive operations are outside default delegated
authority. Never present unverified work as verified or integration-ready.
8. Do not add secrets, proprietary code, user data, private logs, or project-specific private settings.
9. Keep the README catalogue accurate. Avoid splitting nearly identical prompts into many files.
10. Automated placeholder detection is heuristic and does not establish complete semantic compliance. Keep prompts paste-and-run and rely on human review for cases the checks cannot reliably distinguish from legitimate syntax or examples.

## Change checklist

- Is the task and expected output unambiguous?
- Is the content inside a standalone copyable code fence?
- Does the prompt read as one complete instruction, with no slot the reader must fill in first?
- Does the catalogue row show the right mode and the right input (paste, repo, or chat)?
- Are destructive/risky actions appropriately bounded?
- Can a model without tools report inability rather than falsely claiming execution?
- Is the new entry genuinely different from existing prompts?
- Does the README link to it correctly?

The catalogue checks are dependency-free: `python3 -m unittest discover -s tests` covers catalogue rows, links, anchors, fences, heuristic placeholder detection, the mode stated in each file, and the input convention. One GitHub workflow runs them on pull requests (public repository: eligible free GitHub Actions CI). No additional scripts, packages, or lockfiles are needed. Never claim checks were executed unless they were.

## Owner-Approval Boundaries

Unless explicitly requested by the repository owner, do not:
- Merge or close pull requests or issues.
- Publish packages, releases, or release tags.
- Rewrite Git history or force-push.
- Delete branches, stashes, backups, or tags.
- Discard or revert user modifications.
- Send external communications or contact third parties.
- Spend funds or modify external cloud or infrastructure settings.

Read-only inspection, local scratch work, and temporary verification on isolated branches or worktrees are permitted.

## Local-first qualification and CI

- Run the documented local tests and checks before integration; hosted CI mirrors them and does not replace local verification.
- Qualification evidence must be tied to the exact candidate commit and the relevant dependency/build versions. Report local verification as local; a missing, skipped or incomplete run is not a pass.
- This is a public repository: eligible free automatic GitHub Actions CI on standard hosted runners is retained for push and pull requests. Do not add paid or larger runners.
- The GitHub Actions additional spending budget is $0. Do not enable paid features or dispatch hosted workflows without explicit owner authorization.
- The automatic `catalogue.yml` workflow remains enabled for push and pull requests with `concurrency` and `cancel-in-progress: true`.
- Workflows keep `concurrency` configured. Build, test and check workflows cancel superseded runs (`cancel-in-progress: true`); release, publish and production-deploy workflows keep `cancel-in-progress: false` and their existing serialization and approval safeguards.
- Never weaken tests, tolerances, scientific-validation requirements, branch protections, rulesets or release safeguards to reduce CI usage.
