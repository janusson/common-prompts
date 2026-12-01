# Documentation

Implement. Accurate docs that separate stated from inferred behavior. Paste code below this prompt for **Quick**; use **Full** to reconcile this repository's docs with what the code actually does.

## Prompt — Quick

```text
Generate documentation for the code below this prompt.

Produce a module or purpose overview in two or three sentences; a public API reference giving each export's signature, parameters, return value, errors, and an example; a minimal copy-pasteable usage example; and known limitations and non-goals.

Match the documentation style already used in this repository and write for the audience implied by the code's callers. Do not document private internals. Mark anything you inferred rather than read as inferred.
```

## Prompt — Full

```text
Compare one user-important area of this repository's README, docs, CLI help, examples, or API reference against the current implementation and tests. Check related open pull requests before editing.

Identify the single most misleading or outdated claim. Verify the actual behavior, then make the minimal documentation correction on an isolated branch. Do not quietly change runtime behavior to match incorrect documentation; if a claim needs functional work, report it as a separate issue.

Run the applicable examples, lint, or build checks, or state clearly what could not be run. Report the original claim, the verified behavior, the changed file, and the evidence. No automatic merge or release.
```

Notes: Add a word limit or a required section such as migration notes to the conversation when you need it.
