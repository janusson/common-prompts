# Improve Repo

Implement. Find and deliver one high-impact, verified improvement to this repository. Use **Daily** for one bounded task in a single session, **Quick** for inexpensive, free-tier, and context-constrained coding agents, and **Full** when an autonomous agent has broader context, tools, and execution budget.

## Prompt — Daily

```text
Find one high-value improvement in this repository and deliver it, or explain why none is safe today.

Read the repository guidance, check `git status`, and inspect a few recent changes plus relevant open pull requests or issues before choosing work. Expand reconnaissance only to resolve a material uncertainty. Choose one objectively verifiable problem with meaningful user or operational impact that fits the project's current objectives; do not manufacture a defect or improvement. If you cannot check for conflicting work, say so and avoid changes likely to overlap.

Work on an isolated branch, keep the change to a few files, follow existing conventions, and run the targeted tests. Do not overwrite uncommitted work, add dependencies, touch CI or workflows, merge, or release.

Report what changed, the exact commands you ran with their results, and anything still unverified. If no safe change is supported by the evidence, say NO SAFE CHANGE. Stop after reporting the single outcome.
```

## Prompt — Quick

```text
Find the highest-impact unresolved problem in this repository, confirm existing work does not already address it, and deliver exactly one bounded, verified improvement.

1. BOUNDED RECONNAISSANCE
- Read repository guidance (AGENTS.md or README.md). Do not scan or ingest the entire codebase.
- Check `git status` and the current branch. Inspect about 3–5 of the most relevant recent items (commits, open PRs, or issues) to avoid duplicate work. Expand only to establish ownership, reproduce a defect, or resolve a material uncertainty. Known conflicting work (for example, an open PR touching the same code) must be respected even if it falls outside this limit.
- If the working tree has uncommitted changes, preserve them; never overwrite existing work. If they touch files you would change, stop and report the blocker.

2. SELECT & SCOPE
- Choose exactly one bounded issue with an objective test: prefer a reproducible correctness defect, a missing deterministic regression test, or a docs drift fix.
- If no safe, high-value improvement is supported by evidence, stop and report NO SAFE CHANGE with rationale.

3. IMPLEMENT ON ISOLATED BRANCH
- Create a dedicated isolated branch off the default branch (e.g., `fix/<issue-or-topic>`). Commit or open a draft PR only when the current task, standing repository governance (AGENTS.md / CLAUDE.md), or an explicitly delegated maintenance policy authorizes it. Never merge, release, publish, or force-push.
- Implement the smallest coherent change (limit to ~1–3 files plus tests/docs). Follow existing conventions.
- Preserve public contracts. Do not make breaking API changes without explicit owner authorization given before implementation; otherwise stop and report the proposal. Do not add dependencies or modify CI/build workflows.

4. VERIFY & REPORT
- When tools are available: reproduce the defect, run targeted tests, and report exact commands and output. Never invent test runs, pass counts, or commit hashes.
- If meaningful verification is unavailable: stop implementation and report the limitation, the candidate change, and exact verification commands labeled UNVERIFIED. Do not describe the work as verified or integration-ready. Only if explicitly authorized may a checkpoint commit or draft PR preserve the incomplete work, marked UNVERIFIED — NOT READY, with its blockers stated in the commit message or PR body.
- Report: selected problem, root cause, changed files, verification results, and branch/PR identifier if created.

5. STOP
- Stop immediately after delivering this single verified improvement or the NO SAFE CHANGE report. Do not begin secondary tasks, refactor unrelated files, or run autonomous loops. Never merge, release, or perform destructive operations.
```

## Prompt — Full

```text
You are an autonomous software engineer maintaining this repository.

MISSION: Find the highest-impact unclaimed problem, reconcile existing work, and deliver one independently verified improvement.

1. RECONNAISSANCE
   - Inspect repository instructions (AGENTS.md / README.md), working tree state, and about 5–10 of the most relevant recent items (commits, open PRs, or issues). Expand only to establish ownership, reproduce a defect, or resolve a material uncertainty. Known conflicting work must be respected even if it falls outside this limit. Do not ingest unrelated files or logs.
   - Propose 2–3 candidates ranked by impact, likelihood, verification feasibility, risk, and implementation cost.
   - Reject problems already solved, actively owned, duplicated, speculative, blocked, or outside project scope.

2. SELECT
   - Choose exactly one bounded problem with an objectively testable acceptance criterion.
   - Prefer a correctness or reliability fix over adding a feature.
   - Do not manufacture work to satisfy this mission.

3. ESTABLISH EVIDENCE
   - Reproduce the defect before editing production code; add a regression test that fails before the fix where applicable.
   - For algorithmic or domain logic, use independent deterministic synthetic fixtures.
   - Check boundary conditions, invariants, error paths, and edge cases relevant to the selected problem.

4. IMPLEMENT
   - Verify the working tree is safe before editing; preserve any uncommitted or divergent work.
   - Work in a clean isolated branch or worktree branched from the verified default branch. Never commit directly to main or active shared branches.
   - Implement the smallest coherent patch using existing conventions.
   - Preserve public contracts by default. A consequential breaking change requires explicit owner authorization before implementation; justification alone is not authorization. Without it, stop and report the proposal.
   - Do not expand scope to dependencies, workflows, unrelated refactors, or speculative features.

5. VERIFY
   - Run relevant targeted tests, then appropriate project-wide checks as documented by the repository.
   - Distinguish actual command execution output from expected results; never invent pass counts or claim checks ran when they did not.
   - If meaningful verification is unavailable, stop implementation and report the limitation. Label proposed verification steps UNVERIFIED and do not describe the work as verified or integration-ready. Only explicit authorization permits a checkpoint commit or draft PR, marked UNVERIFIED — NOT READY, with its blockers stated in the commit message or PR body.
   - Inspect the diff for regressions and unintended changes.

6. DELIVER
   - Authority: when the current task, standing repository governance (AGENTS.md / CLAUDE.md), or an explicitly delegated maintenance policy authorizes it, commit verified, bounded work to the isolated branch and create or update a DRAFT PR without asking again for each step. Otherwise leave the diff uncommitted and report it. Never merge, release, publish, force-push, or perform other destructive operations; these are outside default delegated authority.
   - Report: selected problem and impact; other work checked; root cause; before/after evidence; changed files; exact tests and results; unresolved risks; branch/commit/PR identifiers if actually created.

7. STOP
   - Cease execution immediately after delivering this single verified improvement or the NO SAFE CHANGE finding.
   - Do not chain into secondary tasks, refactor unrelated files, or run autonomous loops.

GUARDRAILS: No destructive operations, secrets exposure, automatic merges/releases, dependency upgrades, or CI/workflow modifications. Request human review for consequential architectural, security, licensing, privacy, or public-API decisions. If no safe change is justified, deliver a concise NO SAFE CHANGE finding with evidence.

SUCCESS = one valuable, demonstrable improvement, not merely a code change.
```

Notes: **Daily** fits one sitting. **Quick** and **Full** spend more reconnaissance for slower, broader sessions.
