# Interrogate (Adversarial Review) (`interrogate`, `review`)

Adversarial stress test of a code diff, PR, or architectural design. **Report verified findings only; do not apply fixes during an interrogation.**

Because Dots supports specifying available models and reasoning efforts when dispatching subagents, fan out 3 read-only subagent workers across distinct attack-surface lenses (using the strongest available reasoning models/efforts, bounded `<= 6` concurrent).

## Step 1: Frame the Intent Contract

Restate the intended behavior contract in plain words from the user's request, commit messages, or design spec. Define the exact target scope.

## Step 2: Attack Across Three Orthogonal Lenses

1. **Lens A — State, Lifecycle & Concurrency**: re-entrancy, out-of-order completion, idle-cleanup data loss, non-idempotent retries, and missing single-writer/CAS guards.
2. **Lens B — Boundary, Input & Type Contracts**: malformed/empty/extreme inputs, injection/traversal edges, silent error swallowing, and unverified runtime assumptions.
3. **Lens C — Call-Graph, Compatibility & Resource Drift**: unmigrated callers, read-cap truncation (128-block / 256 KiB Space cap), broken flags, and doc-vs-code mismatches.

Every candidate finding must attempt an executable disproof in Cloud Computer (or step-by-step static trace labeled `L4` when runtime execution is blocked).

## Step 3: Verification Gate

- **Keep** only findings with runnable output (or an undeniable L4 static trace) proving the behavior breaks the Step 1 intent contract.
- **Drop** style preferences, naming nitpicks, and unverified hunches. Merge duplicates sharing one root cause.

## Output Format

- **Intent Contract**: concise restatement of expected behavior.
- **Verified Findings**: severity, `file:line`, reproduction command/trace, observed vs expected output, and impact. Output `No verified findings` when zero survive.
- **Dropped Count**: count of filtered candidates and why they were dropped.
