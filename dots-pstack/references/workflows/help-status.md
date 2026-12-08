# Help, Status & Doctor (`help`, `status`, `doctor`)

## `pstack help [<scenario>]`

- **No argument**: output the v0.1 command list (`help`, `status`, `doctor`, `bro`, `man`, `unslop`, `sharpen`, `reframe`, `arch`, `plan`, `interrogate`, `review`, `blast-radius`, `tdd`, `pause`, `resume`) and stop with zero extra tool calls.
- **With `<scenario>`**: recommend the closest matching workflow without executing it, and provide a copy-paste prompt stating goal, pass/fail acceptance check, and runtime proof required.

## `pstack status`

Strictly read-only check:
1. Read the active project `TASKS.md` (or external handover page if no repo `TASKS.md` exists).
2. If tracking GitHub PRs and GitHub connector is authorized, query live PR state and CI checks.
3. Summarize what is done, what is blocked, and the single next atomic step. Never mutate files in `status`.

## `pstack doctor`

Run a read-only probe of current Dots capabilities without guessing from memory:
1. **Cloud Computer**: check whether terminal/Git is authorized and runnable.
2. **Connectors**: check whether GitHub and Google Drive connectors are connected and what scope is active.
3. **Persistence target**: confirm where checkpoints will be saved (Space page, Drive, or Git branch).
4. **Optional `local-overrides`**: check if any user-provided personal overrides are mounted, without requiring them.
