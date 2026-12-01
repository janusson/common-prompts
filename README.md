# Common Prompts

**Copy-and-paste instructions for useful, evidence-based AI work.**

A small, public, vendor-neutral library of 41 reusable prompts for software development, knowledge capture, planning, summarization, and writing. Designed to work across ChatGPT, Claude, Codex, OpenCode, Hermes, and any LLM or autonomous coding agent with varying tool access.

No dependencies, SDK, prompt compiler, or account setup required. Open a file, copy the prompt you need, and paste it directly into your agent.

---

## Quick start

1. **Find a task**: Browse the [Prompt catalogue](#prompt-catalogue) below by category.
2. **Copy the prompt**: Open the prompt file and copy only the text inside the `Prompt` code fence (choose **Quick** or **Full** where available).
3. **Paste into your agent**: Every prompt is a complete, self-contained instruction — there is nothing to fill in first. Where a prompt takes input, paste the code, text, or brief directly below it in the message. Prompts do not grant filesystem or tool permissions on their own.
4. **Verify the results**: Distinguish verified test runs and actual evidence from proposals and hypotheses.

[Worked examples](EXAMPLES.md) show the pattern end to end: a copied prompt, the material pasted below it, and the shape of the answer.

> **Tip for cost-sensitive models**: Use the **Quick** variant of prompts like [Improve Repo](prompts/development/improve-repo.md) or read-only auditing tasks like [Issue Reconciler](prompts/development/issue-reconciler.md). Keep runs bounded to a single task rather than scanning entire repositories.

---

## Prompt catalogue

- [Development](#development) (28 prompts)
- [Knowledge and Continuity](#knowledge-and-continuity) (3 prompts)
- [Planning and Strategy](#planning-and-strategy) (1 prompt)
- [Ideation](#ideation) (3 prompts)
- [Summarization and Synthesis](#summarization-and-synthesis) (3 prompts)
- [Writing and Editorial](#writing-and-editorial) (3 prompts)

**Input** says what the prompt needs from you: **Paste** (material you supply directly below the prompt), **Repo** (the agent reads the repository), or **Chat** (the conversation so far). Where a prompt works either way, both are named.

### Development

| Prompt | Purpose | Mode | Input |
| --- | --- | --- | --- |
| [Improve Repo](prompts/development/improve-repo.md) | Find and deliver one high-value verified improvement; Daily + Quick + Full variants | Implement | Repo |
| [Bug Hunter](prompts/development/bug-hunter.md) | Reproduce and correct a bounded defect | Implement | Repo |
| [Feature Scaffolding](prompts/development/feature-scaffolding.md) | Convention-aware feature implementation; Quick + Full variants | Implement | Paste or Repo |
| [Safe Refactor](prompts/development/safe-refactor.md) | Behavior-preserving cleanup with verification plan; Quick + Full variants | Implement | Paste or Repo |
| [Module Stub](prompts/development/module-stub.md) | Minimal production-ready module skeleton safe to evolve | Implement | Paste |
| [SQL From A Question](prompts/development/sql-from-question.md) | Turn a question and a schema into a query plus a validation check | Implement | Paste |
| [API Interface Design](prompts/development/api-interface-design.md) | Settle public contracts, types, and trade-offs before implementation | Design | Paste |
| [Name Things](prompts/development/naming.md) | Propose and justify names for a function, table, or config key | Design | Paste |
| [Spec To Checklist](prompts/development/spec-to-checklist.md) | Turn a requirement into testable acceptance criteria before building it | Plan | Paste |
| [Explain This Code](prompts/development/explain-code.md) | Orient in unfamiliar code before changing it | Review | Paste |
| [Code Review](prompts/development/code-review.md) | Severity-tagged review of a diff or an active branch; Quick + Full variants | Review | Paste or Repo |
| [Pre-Push Self-Review](prompts/development/self-review.md) | Review your own diff before pushing or requesting review | Review | Paste |
| [Review Comments To Plan](prompts/development/review-comments-to-plan.md) | Collapse scattered review feedback into one ordered fix list | Plan | Paste |
| [Commit Message](prompts/development/commit-message.md) | Turn a diff into a message a reviewer can follow | Write | Paste or Repo |
| [PR Description](prompts/development/pr-description.md) | Draft a reviewer-facing summary of a branch | Write | Paste or Repo |
| [Documentation](prompts/development/documentation-generation.md) | Generate docs for pasted code, or reconcile repo docs with behavior; Quick + Full variants | Docs | Paste or Repo |
| [Error Diagnosis](prompts/development/error-diagnosis.md) | Structured triage separating hypothesis from verified fix; Quick + Full variants | Debug | Paste |
| [Error Message Auditor](prompts/development/error-message-auditor.md) | Improve diagnostic accuracy and actionability without changing behavior | Audit | Repo |
| [Failure-Path Auditor](prompts/development/failure-path-auditor.md) | Catch silent failures, unhandled errors, and misleading fallbacks | Implement | Repo |
| [Security Auditor](prompts/development/security-auditor.md) | Review one bounded area for security weaknesses and threat vectors | Audit | Repo |
| [Concurrency Auditor](prompts/development/concurrency-auditor.md) | Find races, deadlocks, and unsafe shared state in services and caches | Audit | Repo |
| [Dead Code Auditor](prompts/development/dead-code-auditor.md) | Identify genuinely unused code before cleanup to avoid deleting live code | Audit | Repo |
| [Invariant Auditor](prompts/development/invariant-auditor.md) | Verify math, accounting, scientific, or temporal invariants | Audit | Repo |
| [Performance Scout](prompts/development/performance-scout.md) | Diagnose a bottleneck, or measure and fix one; Quick + Full variants | Implement | Paste or Repo |
| [Test Suite](prompts/development/test-suite.md) | Write tests for pasted code, or fill the most consequential gap; Quick + Full variants | Implement | Paste or Repo |
| [Regression Test](prompts/development/regression-test.md) | Lock in a bug with a failing test that proves the fix | Implement | Paste |
| [Issue Reconciler](prompts/development/issue-reconciler.md) | Detect stale, duplicate, resolved, or actively owned issues | Audit | Repo |
| [Release Notes](prompts/development/release-notes.md) | Draft a changelog from actual git commits and pull requests | Archive | Repo |

### Knowledge and Continuity

| Prompt | Purpose | Mode | Input |
| --- | --- | --- | --- |
| [Archive Conversation](prompts/knowledge/archive-conversation.md) | Create an Obsidian-ready session record; Compact + Detailed variants | Archive | Chat |
| [Agent Handoff](prompts/knowledge/agent-handoff.md) | Preserve verified state so a different model or session can continue | Handoff | Chat |
| [Repo Tour](prompts/knowledge/repo-tour.md) | Orient a new contributor or agent to an unfamiliar repository | Knowledge | Repo |

### Planning and Strategy

| Prompt | Purpose | Mode | Input |
| --- | --- | --- | --- |
| [Next Best Action](prompts/planning/next-best-action.md) | Select one justified, high-priority task from an active project | Plan | Chat or Repo |

### Ideation

| Prompt | Purpose | Mode | Input |
| --- | --- | --- | --- |
| [Brainstorm Ideas](prompts/ideation/brainstorm.md) | Generate a broad set of candidate concepts with risks before committing | Ideate | Paste |
| [Assumption Surfacing](prompts/ideation/assumption-surfacing.md) | Expose hidden assumptions and risks before committing to a decision | Plan | Paste |
| [Convergent Selection](prompts/ideation/convergent-selection.md) | Evaluate candidate options against criteria and pick a defensible path | Plan | Paste |

### Summarization and Synthesis

| Prompt | Purpose | Mode | Input |
| --- | --- | --- | --- |
| [Layered Summary](prompts/summarization/layered-summary.md) | Multi-depth summary (1 sentence, 1 paragraph, 5 bullets) and open gaps | Review | Paste |
| [Action Extraction](prompts/summarization/action-extraction.md) | Convert unstructured communication into a trackable work list | Archive | Paste |
| [Cross-Source Synthesis](prompts/summarization/cross-source-synthesis.md) | Merge overlapping sources without flattening genuine disagreement | Knowledge | Paste |

### Writing and Editorial

| Prompt | Purpose | Mode | Input |
| --- | --- | --- | --- |
| [Draft From Brief](prompts/writing/draft-from-brief.md) | Produce a constrained first draft shaped by explicit rules | Write | Paste |
| [Editorial Pass](prompts/writing/editorial-pass.md) | Improve writing with a structured changelog without full rewrites | Review | Paste |
| [Tone Shift](prompts/writing/tone-shift.md) | Adapt voice across audiences without altering substantive facts | Write | Paste |

---

## Understanding the modes

Each prompt operates under a defined behavioral mode that sets clear boundaries for what the agent should and should not do:

### Read-Only & Analysis Modes
- **Audit / Review**: Inspect code, diffs, security posture, invariants, or performance. Report findings with exact line references; do not modify files.
- **Plan / Ideate**: Formulate priorities, surface hidden assumptions, brainstorm alternatives, or select next actions.
- **Archive / Handoff / Knowledge**: Record session notes, distill repo context, or transfer state between models and sessions without touching files.
- **Design / Debug**: Explore architectural interfaces or triage error symptoms before making code changes.

### Implementation Modes
- **Implement / Docs**: Make bounded code, test, or documentation edits only when the agent has verified file/terminal access and a safe working tree. The agent must run tests or report blockers honestly if verification tools are unavailable.
- **Write**: Generate text from material you paste — a commit message, PR description, first draft, or rewritten passage — without editing files.

> **Important**: Financial, medical, security, privacy, and other high-impact decisions require human review. These prompts provide structured processes, not a substitute for domain expertise or independent verification.

---

## Operating principles

[AGENTS.md](AGENTS.md) holds the authoritative rules for agents that maintain this library. What every prompt here assumes:

- **Evidence before edits.** Inspect current code and ongoing work; reproduce consequential defects before altering behavior.
- **One meaningful outcome per run.** Small, complete changes beat sprawling refactors, and `NO SAFE CHANGE` or `INSUFFICIENT EVIDENCE` is a valid result.
- **Honest verification.** A claimed test pass is proof of nothing unless the agent ran it. Expect explicit statements about what was executed, what was assumed, and what is only proposed.

The remaining maintenance rules — isolated branches, safe autonomy, preserved context, vendor neutrality — apply to agents working on this repository and are specified in [AGENTS.md](AGENTS.md).

---

## Adding a prompt

1. Keep each entry short, task-specific, and immediately copyable.
2. Follow the standard template: title (`# Title`), one-line usage note opening with the mode word from the catalogue, `## Prompt` heading, copyable prompt inside a fenced ```` ```text ```` block, and a single `Notes:` line. Optional Quick/Full variants may use their own headings.
3. Write the prompt so it works as pasted: no placeholders or fill-in variables. Refer to context supplied in the conversation ("the code below this prompt", "this repository") and bake a sensible default into the text when a count, format, or tone matters.
4. Ensure instructions work across models and do not assume tool availability.
5. Add the entry to the [Prompt catalogue](#prompt-catalogue) in this README.
6. Review the full maintenance rules in [AGENTS.md](AGENTS.md).

---

## License

[MIT](LICENSE). Reuse, adapt, and share freely.
