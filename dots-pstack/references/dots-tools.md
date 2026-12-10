# OpenAI Dots Runtime & Tool Boundaries

This reference documents verified runtime facts for OpenAI Dots so workflows never rely on unverified assumptions or platform-foreign tools.

## 1. Capability Layers

| Layer | Capabilities | Notes & Prerequisites |
| --- | --- | --- |
| **OpenAI Native (Built-in)** | Web search, Cloud Computer (terminal, file I/O, Git), Cloud Browser, Image gen/vision, Built-in Subagents, ChatGPT Library & Space pages/files, Memory, Scheduled tasks | Available out of the box (exact UI/quota depends on account & workspace). |
| **Official Connectors** | GitHub (repos, issues, PRs), Google Drive / Docs / Sheets / Slides, Email / Calendar, Windows desktop connector | Each connector requires explicit user authorization; read-only vs write access depends on granted scopes. |
| **Personal Extensions (Optional)** | Custom MCP servers or local bridges (see `examples/local-overrides.example.md`) | Strictly excluded from the `dots-pstack` open-source core. |

## 2. Verified Runtime Constraints

1. **No automatic filename loading**: Unlike Codex (which auto-discovers `AGENTS.md` up to 32 KiB), Dots does NOT auto-load `INDEX.md` or `TASKS.md` just because those files exist. Use the explicit loading rules in `INSTRUCTIONS.md`; routine read-only lookups do not require a full startup.
2. **Space page & context read limits**: Space page excerpts are capped at 128 blocks / 256 KiB per read, and read payloads are not guaranteed to stay in active context indefinitely across long sessions. Keep `INSTRUCTIONS.md` and `INDEX.md` modular and compact, and re-read target sections before editing.
3. **Subagent lifecycle & model routing**:
   - Subagents can be dispatched in parallel and accept explicit model & reasoning-effort parameters when available.
   - Total creation cap, hard parallel cap, and nested subagent support are unverified across all environments—keep active concurrent subagents bounded (`<= 6` per wave) and keep subagents single-level (no nested subagent spawning).
   - Retained subagent conversation history does NOT guarantee the underlying process or cloud state is still alive.
4. **Cloud Computer terminal & sandbox quirks (verified in practice)**:
   - **Private GitHub repos over HTTPS**: Cloud Computer terminal lacks interactive credential prompts and fails private HTTPS `git clone`/`fetch` with exit code `128` (`terminal prompts disabled`). Fetch private repo files via the authorized GitHub connector (verifying blob SHAs) and stage them into the sandbox when running checks.
   - **Read-only sandbox `TMPDIR`**: In restricted or read-only subagent sandboxes, Python `tempfile` / `unittest` may fail with `FileNotFoundError: No usable temporary directory found`. Run verification inside an explicitly created writable temp directory (e.g., setting `TMPDIR` to a scratch folder and cleaning up afterward).
5. **Cloud persistence vs idle cleanup**: Cloud Computer files and browser state persist across runs, but exact idle-cleanup windows and environment-reset retention are unspecified. Never treat Cloud Computer local disk as your sole durable store—sync checkpoints externally to Space, Google Drive, or Git branches.
6. **Optimistic concurrency instead of cross-tool locks**: There is no cross-tool locking mechanism. Guard shared writes using native version/content checks:
   - Space partial edits: match original content before applying.
   - Library replacements: check current version.
   - Google Docs writes: enforce version consistency.
   - GitHub file updates: pass the current file blob SHA.
   - Shared `TASKS.md` / handover pages: enforce single-writer (coordinator only).
