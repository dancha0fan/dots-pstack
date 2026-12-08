# Architect & Plan (`arch`, `plan`)

Sketch data shapes, ownership, and boundaries before writing implementation code (`Foundational Thinking`, `Model the Domain`).

## Steps (`pstack arch`)

1. **Trace touched boundaries**: read callers, data flow, error contracts, and shared-state invariants first.
2. **Sketch 2 to 3 distinct candidate shapes**: define types, function signatures, state ownership, and module boundaries (no strawmen).
3. **Score against a concrete rubric**:
   - Single owner per mutable state
   - Illegal states made unrepresentable
   - Minimal caller surface and reader load
   - Idempotent retry/failure behavior
4. **Pick a base and graft cleanly**: integrate winning insights from first principles (`Redesign from First Principles`).
5. **Settle empirical forks**: if two designs differ on measurable behavior (read limits, latency, parser edge cases), run a quick throwaway script in Cloud Computer before locking the design.

## Multi-Phase Roadmaps (`pstack plan`)

When work spans multiple PRs or milestones, decompose into verifiable, self-contained slices with explicit dependencies, rollback paths, and per-slice verification commands. Write the agreed plan into project `TASKS.md` (coordinator only).
