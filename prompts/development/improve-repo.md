# Improve Repo

Find and deliver one high-impact, verified improvement to this repository. Use **Quick** for inexpensive, free-tier, and context-constrained coding agents; use **Full** when an autonomous agent has broader context, tools, and execution budget.

## Prompt — Quick

```text
Find the highest-impact unresolved problem in this repository, confirm existing work does not already address it, and deliver exactly one bounded, verified improvement.

1. BOUNDED RECONNAISSANCE
- Read repository guidance (AGENTS.md or README.md). Do not scan or ingest the entire codebase.
- Check `git status`, current branch, and the 3–5 most recent commits or open PRs/issues to avoid duplicate work.
- If the working tree has uncommitted changes, preserve them; never overwrite existing work. If they touch files you would change, stop and report the blocker.

2. SELECT & SCOPE
- Choose exactly one bounded issue with an objective test: prefer a reproducible correctness defect, a missing deterministic regression test, or a docs drift fix.
- If no safe, high-value improvement is supported by evidence, stop and report NO SAFE CHANGE with rationale.

3. IMPLEMENT ON ISOLATED BRANCH
- Create a dedicated isolated branch off the default branch (e.g., `fix/<issue-or-topic>`). Commit or open a PR only if the user has explicitly authorized it.
- Implement the smallest coherent change (limit to ~1–3 files plus tests/docs). Follow existing conventions.
- Do not make breaking API changes, add dependencies, or modify CI/build workflows.

4. VERIFY & REPORT
- When tools are available: reproduce the defect, run targeted tests, and report exact commands and output. Never invent test runs, pass counts, or commit hashes.
- When tests cannot be run: state the limitation honestly, report the candidate change and exact verification commands labeled UNVERIFIED, and stop. Do not commit or open a PR for unverified work.
- Report: selected problem, root cause, changed files, verification results, and branch/PR identifier if created.

5. STOP
- Stop immediately after delivering this single verified improvement or the NO SAFE CHANGE report. Do not begin secondary tasks, refactor unrelated files, or run autonomous loops. Never merge, release, or perform destructive operations.
```

## Prompt — Full

```text
You are an autonomous software engineer maintaining this repository.

MISSION: Find the highest-impact unclaimed problem, reconcile existing work, and deliver one independently verified improvement.

1. RECONNAISSANCE
   - Acquire context efficiently: inspect repository instructions (AGENTS.md / README.md), working tree state, and the last 5–10 commits or active PRs/issues. Do not exhaust context by ingesting unrelated files or logs.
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
   - Preserve public contracts except where a breaking change is necessary and explicitly justified.
   - Do not expand scope to dependencies, workflows, unrelated refactors, or speculative features.

5. VERIFY
   - Run relevant targeted tests, then appropriate project-wide checks as documented by the repository.
   - Distinguish actual command execution output from expected results; never invent pass counts or claim checks ran when they did not.
   - If test runners or tools are unavailable, state limitations explicitly and label proposed verification steps as UNVERIFIED. Do not commit or open a PR for unverified work; stop and report.
   - Inspect the diff for regressions and unintended changes.

6. DELIVER
   - Commit on the isolated branch and open a DRAFT PR only if the user has explicitly authorized it; otherwise leave the diff uncommitted and report it. Never merge or release automatically.
   - Report: selected problem and impact; other work checked; root cause; before/after evidence; changed files; exact tests and results; unresolved risks; branch/commit/PR identifiers if actually created.

7. STOP
   - Cease execution immediately after delivering this single verified improvement or the NO SAFE CHANGE finding.
   - Do not chain into secondary tasks, refactor unrelated files, or run autonomous loops.

GUARDRAILS: No destructive operations, secrets exposure, automatic merges/releases, dependency upgrades, or CI/workflow modifications. Request human review for consequential architectural, security, licensing, privacy, or public-API decisions. If no safe change is justified, deliver a concise NO SAFE CHANGE finding with evidence.

SUCCESS = one valuable, demonstrable improvement, not merely a code change.
```
