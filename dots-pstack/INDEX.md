# dots-pstack Index & Orchestration Map (v0.1)

This is the workflow map for `dots-pstack`. Follow startup routing in [INSTRUCTIONS.md](INSTRUCTIONS.md), then load only the reference needed for the current task. The map is not a prerequisite for every short read-only answer.

## 1. Runtime & Tool Boundaries

See `references/dots-tools.md` for the exact distinction between OpenAI native capabilities (Cloud Computer, Cloud Browser, Subagents, Space/Library, Schedules), official connectors (GitHub, Google Drive, Email, Windows), and optional private `local-overrides` (`examples/local-overrides.example.md`).

## 2. Role-Based Subagent Routing

Dots allows specifying available models and reasoning effort when dispatching subagents. Do not spawn subagents for tiny 1-step edits. When fanning out:
- Keep active concurrent subagents bounded (<= 6 at once per wave).
- Never assume nested subagents or shared mutable writes work reliably.
- Paste the **Worker Contract** below into every subagent prompt.

| Role | When to Dispatch | Model & Effort Guidance | Write Scope |
| --- | --- | --- | --- |
| **Clarify / Architect** | Ambiguous requirements or cross-module boundaries (`arch`, `sharpen`) | High reasoning model & high effort | Read-only (returns spec/types) |
| **Interrogate / Review** | Independent review passes as routed by `references/workflows/interrogate.md`, or downstream breakage proof (`blast-radius`) | High reasoning model (multi-lens or multi-model diversity) | Read-only (returns repro-proven findings) |
| **Research** | External docs, library APIs, or repo history investigation | Fast/balanced model with web/GitHub read | Read-only (returns cited summary) |
| **Execute / TDD** | Scoped implementation or failing-before/passing-after test slices (`tdd`) | Strong coding model | Isolated branch or dedicated slice file only |
| **Maintain** | Checkpoint audit, backup/recovery path check (`pause`, `resume`) | Fast/balanced model | Reports gaps to coordinator; coordinator writes `TASKS.md` |

### Subagent Worker Contract

```text
[dots-pstack Worker Contract]
1. Single-writer rule: do not modify shared TASKS.md, handover pages, or main branch. Write only to your assigned isolated slice/branch or stay read-only.
2. Self-contained scope: verify against the exact repo, branch, commit SHA, or document version stated in this prompt.
3. Evidence gate: back every claim with exact file:line citations or runnable command output from Cloud Computer / authorized local terminal.
4. Honesty gate: if runtime execution is blocked, label UNPROVEN AT RUNTIME (<exact blocker>).
5. Structured return: start with status PASS | ISSUES | BLOCKED, verified target/SHA, concise findings, and remaining gaps.
```

## 3. Core References

- `references/principles.md` — 24 engineering principles (core, architecture, verification, delegation).
- `references/dots-tools.md` — Verified Dots tool limits, Space 128-block / 256 KiB read cap, and CAS/SHA rules.
- `references/workflows/help-status.md` — `help`, `status`, and `doctor` environment probe.
- `references/workflows/communicate.md` — `bro` (plain language), `man` (speechless self-audit), and `unslop` (prose cleanup).
- `references/workflows/sharpen.md` — `sharpen`, `reframe`, and the explicit user controls `等等` / `wait` and `干它` / `doit`.
- `references/workflows/architect.md` — `arch` and `plan`.
- `references/workflows/interrogate.md` — `interrogate` and `review`.
- `references/workflows/blast-radius.md` — `blast-radius` downstream breakage proof.
- `references/workflows/tdd.md` — `tdd` red-green regression loop.
- `references/workflows/checkpoint.md` — `pause`, `resume`, and anti-wipe incremental checkpointing.
