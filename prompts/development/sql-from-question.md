# SQL From A Question

Implement (query writing). Use when you have a question and a schema rather than a query. Paste the schema and the question below this prompt.

## Prompt

```text
Write the SQL query that answers the question below this prompt, using the schema given with it.

Deliver:
- The query, one clause per line
- A plain-language restatement of what it returns, including its grain: one row per what
- Your assumptions about joins, time zones, nulls, and units
- A second query that could contradict the first: a count, a sum to reconcile, or a check that must return zero rows

Prefer explicit joins and readable aliases over clever syntax. Never assume the schema contains something you have not seen. Do not claim the query runs unless you executed it.
```

Notes: Paste the schema with the question, and name the dialect in the conversation when it is not the repository's default.
