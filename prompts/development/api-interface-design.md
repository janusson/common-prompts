# API Interface Design

Read-only (design). Use to settle contracts before implementation.

## Prompt

```text
Design the public interface (signatures only, no implementation) for [COMPONENT] that must support:
[CAPABILITIES LIST]

For each public function/method, provide:
- Signature with types
- One-line purpose
- Preconditions and postconditions
- Error cases and how they surface
- A usage example

Then list 2-3 alternative designs you rejected and why.

Do not invent requirements. Mark assumptions as [assumption].
```

Notes: Goal — surface trade-offs before code. Customize — add versioning or backward-compat constraints; add performance constraints.
