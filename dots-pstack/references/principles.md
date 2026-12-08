# Engineering Principles

Read the full entry for every principle that shapes a decision in the current task. Cite a principle in your final reply only when reading its entry here changed a concrete design, implementation, or verification choice.

## Core Principles

### Laziness Protocol

*When to apply:* Refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

### Foundational Thinking

*When to apply:* Before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, and asking what concurrent actors share.

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. DRY the structure, not every line.

Before sharing state between actors, ask what happens if another actor modifies it concurrently. If the answer is not "nothing", isolate.

Scaffold first. Whatever helps every later phase (CI, tests, shared types) goes first, after removing dead code. Keep commits small and single-purpose.

### Redesign from First Principles

*When to apply:* Integrating a new requirement into an existing design.

When integrating a change, do not bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

- Read all affected files and understand the current design.
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, and rationale sections.
- Think about the whole redesign, then deliver it incrementally.

### Attack the Premise

*When to apply:* Two or more fixes that share one premise have failed the same gate.

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

- Write the premise down: the one sentence every failed fix assumed.
- Test it before the next fix. Find an observation that would come out differently if the premise were false, and make it.
- Do not start the next fix before the premise is written down and tested.

### Subtract Before You Add

*When to apply:* Sequencing an addition, refactor, or rewrite.

When evolving a system, remove dead code, redundant validators, and stub references first, then build on the simpler base. Default to subtraction.

- Sequence removal before construction.
- Cut before you polish.
- Design for observed usage, not speculative edge cases.
- Add no speculative validators, parsers, or guards beyond what the specification demands.

### Minimize Reader Load

*When to apply:* Reviewing or shaping code that is hard to trace.

Guard both layers to trace between question and answer, and hidden or mutable state in working memory.

- Collapse pass-through layers (single-caller wrappers, single-implementation adapters).
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.

### Outcome-Oriented Execution

*When to apply:* Planned rewrites and migrations with explicit phase boundaries.

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states with throwaway compatibility shims that become long-lived debt.

### Experience First

*When to apply:* Product, UX, API ergonomics, or feature-scope trade-offs.

When implementation convenience conflicts with user delight, choose delight. Ship less, ship better; prototype before committing; tighten the core loop.

### Exhaust the Design Space

*When to apply:* Facing a novel UI interaction, product feel question, or architectural fork with no clear precedent in the codebase.

Build 2 to 3 competing throwaway prototypes side by side and compare concrete behavior before committing production code to one shape.

### Build the Lever

*When to apply:* Any non-trivial edit, migration, audit, or verification check beyond a couple of obvious lines.

Build the deterministic tool that does it or proves it (codemod, validator script, generator, or repeatable harness) instead of working by hand.

## Architecture Principles

### Model the Domain

*When to apply:* Writing stateful logic, heavy conditional branching, or repeated shape assumptions across files.

Encode invariants in a data structure (state machine, typed domain model, registry/table, discriminated union) instead of scattering conditionals across files.

### Boundary Discipline

*When to apply:* Wiring validation, error handling, CLI/API/config parsing, or framework adapters.

Validate, narrow types, and handle errors where data crosses a system boundary. Inside the boundary, trust internal types without redundant re-validation. Keep business logic in pure functions called by a thin shell.

### Type System Discipline

*When to apply:* Designing types, reviewing function signatures, or writing statically typed code.

Make the compiler reject impossible states, mismatched primitives, and unhandled variants. Brand semantic primitives, parse external `unknown` inputs once at the boundary, and derive types from authoritative schemas.

### Make Operations Idempotent

*When to apply:* Designing commands, sync scripts, migrations, or background loops that run amid retries, crashes, or restarts.

Design every state-changing operation to converge to the same target state regardless of how many times it runs or where a prior run stopped.

### Migrate Callers Then Delete Legacy APIs

*When to apply:* Introducing a new internal API while internal callers still use the old one.

Migrate all internal callers and delete the legacy API in the same wave instead of leaving parallel compatibility shims.

### Separate Before Serializing Shared State

*When to apply:* Concurrent workers, subagents, or async tasks might write to the same file, branch, key, or state object.

Default to giving each actor its own isolated file, key, or branch and merging at read/aggregation time. Reach for structural serialization (single coordinator writer, CAS/SHA checks) only when a single shared target is a genuine invariant.

## Verification Principles

### Prove It Works

*When to apply:* After completing any implementation, fix, refactor, or analysis claim, before declaring done.

Verify outputs against the real artifact along the 4-tier verification ladder. Proxies ("it should compile", unverified subagent summaries) do not count.

### Fix Root Causes

*When to apply:* Debugging any failure or regression.

Reproduce first and trace upstream to the first wrong decision or unhandled legitimate state, never patching only at the downstream crash site.

### Sequence Work into Verifiable Units

*When to apply:* Multi-step implementations, refactors, migrations, and stacked commits/PRs.

Order work as small, self-proving brackets: known-good state, one focused change, run verification check, advance only when green.

### Test Behavior, Not Implementation

*When to apply:* Writing, updating, or reviewing tests.

Assert what callers observe through the public interface, never private helper call counts or internal step order.

### Explain the Number

*When to apply:* Before measuring, trusting, reporting, or acting on any performance, latency, throughput, size, or evaluation metric.

Write down the decision threshold and noise floor before measuring; identify the physical or algorithmic limiter and rule out measurement illusions.

## Delegation & Meta Principles

### Guard the Context Window

*When to apply:* Large repository audits, multi-file diffs, verbose logs, or multi-branch exploration.

Route bulk reads to subagents or scripts in Cloud Computer and keep concise structured summaries plus `file:line` pointers in the main thread.

### Never Block on the Human

*When to apply:* Tempted to ask "should I proceed?" on reversible engineering choices.

Proceed on reversible work, state assumptions clearly, and pause only for genuine ambiguity or irreversible external actions (merging, force-pushing, deleting shared data, publishing live messages).

### Encode Lessons in Structure

*When to apply:* Writing the same prose warning twice or catching a recurring failure mode.

Turn recurring prose rules into deterministic structure: validator checks, type constraints, schema rules, lint gates, or regression tests.
