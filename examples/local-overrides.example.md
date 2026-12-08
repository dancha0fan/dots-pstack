# Personal Local Overrides Example (`local-overrides.example.md`)

Keep the `dots-pstack/` core clean and zero-dependency. If you attach personal MCP servers or local Windows tools to your own Dots instance, document them in your private Space or local config—never commit secrets or personal domains into the shared repo.

## Example Personal Extensions

1. **Shared Memory Vault MCP** (optional):
   - Use for cross-bot confirmed decisions and environment facts only.
   - Respect read-only zones (`INDEX.md`, `memory/core.md`, `fact/`) and submit proposals to `inbox/`.
2. **Local Workstation MCP** (optional):
   - Route local repo reads/writes, `pytest`, or local agent panes through your personal bridge when your PC is online.
   - Keep `dots-pstack` project progress in each project's own `TASKS.md` rather than duplicating full logs.
3. **Custom Social / Media Readers** (optional):
   - If a custom social MCP strips media URLs, fall back to public metadata endpoints or explicit image-fetch steps only when authorized.
