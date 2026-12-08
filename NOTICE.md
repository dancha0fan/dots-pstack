# Third-Party Notices and Provenance

`dots-pstack` is an OpenAI Dots adaptation derived from the following MIT-licensed open-source projects:

- **Gemini App adaptation (`gemini-pstack`)**: [`klarkxy/gemini-pstack`](https://github.com/klarkxy/gemini-pstack), baseline commit `9de5f5bd7b9553e581890f2098721a00f00faebf` (`Copyright (c) 2026 klarkxy`, MIT License).
- **Upstream `pstack`**: [`cursor/plugins/tree/main/pstack`](https://github.com/cursor/plugins/tree/main/pstack), version `0.15.51`, baseline commit `aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb` (`Copyright (c) 2026 Lauren Tan`, MIT License).
- **Upstream `deslop` checklist concepts**: [`cursor/plugins/tree/main/cursor-team-kit/skills/deslop`](https://github.com/cursor/plugins/tree/main/cursor-team-kit/skills/deslop) (`Copyright (c) 2026 Cursor`, MIT License).
- **Cross-runtime adaptation concepts**: informed by [`michael-denyer/pstack-claude`](https://github.com/michael-denyer/pstack-claude) (`Copyright (c) 2026 Michael Denyer`, MIT License).

## Intentional OpenAI Dots Policy Forks

Deviations from upstream Cursor `pstack` and `gemini-pstack` that reflect verified OpenAI Dots runtime behavior:

1. **Explicit startup loading (`INSTRUCTIONS.md` + `INDEX.md`)**: Unlike Codex (`AGENTS.md`, 32 KiB auto-load cap), Dots does not auto-load `INDEX.md` or `TASKS.md` by filename. `INSTRUCTIONS.md` is kept compact for Custom Instructions and explicitly instructs Dots to read `INDEX.md` and project `TASKS.md` at startup.
2. **Model-routed role orchestration**: Unlike Gemini App subagents (which share one platform model pool), Dots supports specifying available models and reasoning efforts when dispatching subagents. `dots-pstack` encodes role-based model routing (heavy reasoning for `arch`/`interrogate`, fast execution for scoped reads) while keeping concurrent active fan-out bounded and safe.
3. **Single-writer & optimistic-concurrency state**: Because Dots has no cross-tool lock (though Space, Library, Google Docs, and GitHub support CAS/version/SHA checks), subagents write only to isolated slices/branches while only the main coordinator updates shared `TASKS.md` or handover pages.
4. **Anti-wipe incremental checkpointing**: Because Dots cloud workspaces and subagent trees have unspecified idle-cleanup windows, `checkpoint.md` requires incremental external writes after every atomic step instead of relying solely on manual `pause`.
5. **Zero private-dependency core (`local-overrides` separation)**: The `dots-pstack/` runtime core assumes only native OpenAI Dots capabilities plus optional official connectors (GitHub, Google Drive, Windows). Private MCP servers stay isolated in `examples/local-overrides.example.md`.
