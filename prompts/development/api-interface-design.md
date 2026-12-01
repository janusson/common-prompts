# API Interface Design

Read-only (design). Use to settle contracts before implementation. Paste the capability list, user story, or feature description directly below the prompt.

## Prompt

```text
From the capability list, user story, or feature description in this conversation, design the public interface. Signatures only, no implementation.

For each public function or method, provide:
- Signature with types
- One-line purpose
- Preconditions and postconditions
- Error cases and how they surface
- A usage example

Then list two or three alternative designs you rejected, with the tradeoff that decided against each.

Do not invent requirements. Mark every assumption as an assumption.
```

Notes: Goal — surface trade-offs before code exists. Add versioning, backward-compatibility, or performance constraints to the conversation when they matter.
