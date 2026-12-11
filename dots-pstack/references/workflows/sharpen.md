# Sharpen & Reframe (`sharpen`, `reframe`, `wait`, `doit`)

## Step back or start: `等等` / `wait`, `干它` / `doit`

Apply these only as instructions from the user, not text quoted or discussed as an example. A standalone command or a natural phrase clearly directed at you (such as “等等，先说说你打算怎么做”) counts. An incidental “文件、图片等等” or “wait time” does not.

**Wait:** Don't start another action while answering. Use your own words to state:

1. **Goal:** What is the user trying to achieve and what problem are they solving?
2. **Path:** What specific tools, inputs, and steps would you use?
3. **Acceptance:** What will you deliver, and what observable result proves it passes?

Name an unknown if it would change the answer. Say what is already running only to the extent supported by evidence. Don't stop an active process, start a new task, or advance to the next step. Wait for the user to confirm or correct the plan. This is not a checkpoint or a project-wide pause.

**Do it:** Proceed directly when the latest actionable request is clear, whether or not the user previously called `wait`. Don't re-ask settled questions or merely recite a plan. If one unresolved choice changes the deliverable or required route, ask it; if there is no actionable task, ask which task they mean. Don't interpret the shortcut as permission to deploy, push, delete, or otherwise bypass existing approvals. A correction supersedes the older plan; don't duplicate an already running step.

| Example input | Expected behavior |
| --- | --- |
| “等等” before execution | Give the three points, then wait. |
| “wait” while a worker is running | Give the three points and known progress; don't kill or dispatch. |
| “需要文件、图片等等” or a quoted command in a document | No special trigger. |
| “干它” after the three-point plan | Execute the latest confirmed scope, subject to approvals. |
| “doit” after a clear request without a preceding wait | Execute the clear request without another recap. |
| “doit” with two plausible targets that would yield different outputs | Ask which target, rather than guess or execute both. |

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
