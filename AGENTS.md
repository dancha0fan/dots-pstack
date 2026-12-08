# AGENTS.md (For Coding Agents Working on `dots-pstack`)

This file governs engineering agents editing the `dots-pstack` repository itself.

## Repository Invariants

1. **Clean Open-Source Core**: Files inside `dots-pstack/` (except `examples/`) MUST NOT reference private personal MCPs, private domains, credentials, or Gemini/Cursor-only primitives (`invoke_subagent`, `execute_bash`, `get_skill_resources`, `skills:save_skill`, `~/.cursor`, `/deslop`, `artifacts/planner/task.md`).
2. **Reachability**: Every `.md` file under `dots-pstack/references/` MUST be reachable via `references/...` links from `dots-pstack/INSTRUCTIONS.md` or `dots-pstack/INDEX.md`.
3. **Read-Cap Safety**: Keep `dots-pstack/INSTRUCTIONS.md` compact (< 8 KiB) so it fits cleanly inside Dots Custom Instructions and Space/Codex read caps.
4. **Verification Gate**: Before committing or pushing, run:

```sh
python3 tools/validate.py
python3 -m unittest discover -s tests -v
```
