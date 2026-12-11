# dots-pstack

[简体中文](README.md) | English

An OpenAI Dots native adaptation (v0.1) of [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) (`v0.15.51`) and [`klarkxy/gemini-pstack`](https://github.com/klarkxy/gemini-pstack): 24 engineering principles, a 4-tier verification ladder (`Prove It Works`), and practical workflows tailored to OpenAI Dots runtime boundaries.

## Why a Dedicated Dots Adaptation

Porting Cursor or Gemini App skills verbatim into OpenAI Dots breaks on real runtime differences. `dots-pstack` addresses five verified constraints:

1. **Explicit Startup Loading**: Unlike Codex (`AGENTS.md`), Dots does not auto-load `INDEX.md` or `TASKS.md` by filename. [`dots-pstack/INSTRUCTIONS.md`](dots-pstack/INSTRUCTIONS.md) stays compact (< 8 KiB) for Custom Instructions and defines when Dots loads `INDEX.md` and project `TASKS.md` explicitly, respecting Space read limits (128 blocks / 256 KiB).
2. **Model-Routed Subagents**: Dots allows specifying available models and reasoning efforts per subagent dispatch. [`dots-pstack/INDEX.md`](dots-pstack/INDEX.md) maps roles (Clarify/Architect, Interrogate, Research, Execute/TDD, Maintain) to model tiers while bounding concurrent active workers (`<= 6`).
3. **Single-Writer + CAS Discipline**: Dots has no cross-tool lock. Subagents stay read-only or write only to isolated files/branches; only the coordinator updates shared `TASKS.md` or handover pages using native content/version/SHA checks.
4. **Anti-Wipe Incremental Checkpointing**: Cloud Computer workspaces and subagent trees have unspecified idle-cleanup windows. [`checkpoint.md`](dots-pstack/references/workflows/checkpoint.md) requires external checkpoints at meaningful progress, definite blockers, and before pause or handoff.
5. **Clean Core vs Personal Overrides**: The [`dots-pstack/`](dots-pstack/) core assumes only native OpenAI Dots features and optional official connectors (GitHub, Google Drive, Windows). Personal MCPs stay isolated in [`examples/local-overrides.example.md`](examples/local-overrides.example.md).

## 3-Minute Quick Start

Follow [`INSTALL.md`](INSTALL.md):
1. Copy [`dots-pstack/INSTRUCTIONS.md`](dots-pstack/INSTRUCTIONS.md) into your Dots Custom Instructions (or pinned Space page).
2. Place [`dots-pstack/`](dots-pstack/) in your Space, Google Drive, or working repo, then run `pstack doctor`.

## v0.1 Command Reference

| Command | Purpose | Doc |
| --- | --- | --- |
| `pstack help` / `status` / `doctor` | Command list, read-only status check, environment probe | [`help-status.md`](dots-pstack/references/workflows/help-status.md) |
| `pstack bro` / `man` / `unslop` | Plain-language restatement / speechless self-audit / prose cleanup | [`communicate.md`](dots-pstack/references/workflows/communicate.md) |
| `wait` / `等等` · `doit` / `干它` | Restate goal, plan and acceptance; wait / Start the latest clear task | [`sharpen.md`](dots-pstack/references/workflows/sharpen.md) |
| `pstack sharpen` / `reframe` | Deepen rough prompts / align domain terms | [`sharpen.md`](dots-pstack/references/workflows/sharpen.md) |
| `pstack arch` / `plan` | Sketch data shapes & boundaries / multi-PR roadmaps | [`architect.md`](dots-pstack/references/workflows/architect.md) |
| `pstack interrogate` / `review` | Multi-lens adversarial review backed by repros | [`interrogate.md`](dots-pstack/references/workflows/interrogate.md) |
| `pstack blast-radius` | Prove downstream caller invariants outside the diff | [`blast-radius.md`](dots-pstack/references/workflows/blast-radius.md) |
| `pstack tdd` | Failing-before -> minimal fix -> passing-after loop | [`tdd.md`](dots-pstack/references/workflows/tdd.md) |
| `pstack pause` / `resume` | Incremental anti-wipe checkpoint & cold-start resume | [`checkpoint.md`](dots-pstack/references/workflows/checkpoint.md) |

## Validation & Acceptance

- Structural & leak check: `python3 tools/validate.py`
- Unit tests: `python3 -m unittest discover -s tests -v`
- 4-case cold-start acceptance suite for Dots: [`ACCEPTANCE.md`](ACCEPTANCE.md)

## License

MIT License. See [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md).
