# Sharpen & Reframe (`sharpen`, `reframe`)

## `pstack sharpen`

Make the task deeper without adding scope bloat. Before rewriting the prompt, answer four questions concisely:
1. What would a domain specialist inspect or enforce here that the current prompt omits?
2. What raw primary artifact (source code, schema, wire payload, git history, runtime counter) must be read instead of summaries?
3. What deterministic validation script or test applies?
4. What objective external check proves the result is right?

Then output a rewritten execution prompt and **stop without executing the underlying task** unless the user explicitly asked to run immediately.

## `pstack reframe`

1. Distinguish 2 to 3 plausible interpretations if the prompt is underspecified, and name the primary match.
2. Map ad hoc wording to 6 to 10 precise engineering terms, noting which component each term names.
3. Surface hidden production failure modes (concurrency, idle cleanup, missing locks, boundary parsing) and restate the problem cleanly.
