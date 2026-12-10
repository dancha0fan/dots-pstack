# Sharpen & Reframe (`sharpen`, `reframe`)

## `pstack sharpen`

If one missing choice changes what will be made, which method is allowed, or what passes acceptance, ask that one question before applying the full checklist. Once the user clarifies, follow the latest request; do not ask for discarded details or execute a request for draft text only.

For a task that benefits from a full rewrite, answer four questions concisely:
1. What would a domain specialist inspect or enforce here that the current prompt omits?
2. What raw primary artifact (source code, schema, wire payload, git history, runtime counter) must be read instead of summaries?
3. What deterministic validation script or test applies?
4. What objective external check proves the result is right?

Then output a rewritten execution prompt and **stop without executing the underlying task** unless the user explicitly asked to run immediately.

## `pstack reframe`

1. Distinguish 2 to 3 plausible interpretations if the prompt is underspecified, and name the primary match.
2. Map ad hoc wording to 6 to 10 precise engineering terms, noting which component each term names.
3. Surface hidden production failure modes (concurrency, idle cleanup, missing locks, boundary parsing) and restate the problem cleanly.
