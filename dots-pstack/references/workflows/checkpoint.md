# Anti-Wipe Checkpointing (`pause`, `resume`, Auto-Checkpoint)

Because Dots cloud workspaces and subagent trees may be cleaned on idle—and retained subagent history does not mean the process is still alive—persistence MUST NOT wait for a manual `pause`.

## 1. Incremental Auto-Checkpoint Rule

Save an external checkpoint when a new usable artifact, verified result, or definite blocker appears, and before pausing or handing off work. Routine read-only steps may be batched between checkpoints during uninterrupted work.

- Coordinator (single writer) updates the external checkpoint target (project `TASKS.md`, Space page with original-content check, Google Docs with version check, or Git branch with SHA check).
- Never rely solely on Cloud Computer `/tmp` or local scratch files for long-running state.

## 2. Explicit Pause (`pstack pause`)

1. Stop at an atomic boundary (never leave half-committed edits) and save an external checkpoint.
2. Read back the external checkpoint to confirm all 8 handover fields are saved:
   - Task ID, Original Goal & Constraints, Current Progress, Artifact Paths & Versions/SHAs, Verified Evidence, Remaining Work, Next Atomic Step & Acceptance Check, Blockers / User Decisions.
3. Report the exact checkpoint location so a brand-new Dots session can pick up cold.

## 3. Cold-Start Resume (`pstack resume`)

1. Read `AGENTS.md` and `TASKS.md` (or external handover page) first.
2. Reconcile the original task and artifact versions with the saved checkpoint before taking action. A dispatch timeout is not proof of failure; a completed receipt is not proof the output passed. Do not re-run confirmed completed work: validate the matching result against the current request and report any mismatch before delivery. Do not substitute an older unverified draft or deliver something the user has since withheld.
3. Skip steps whose evidence is still valid and resume at the first unfinished step.
