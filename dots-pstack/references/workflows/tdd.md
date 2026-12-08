# Test-First Red-Green Loop (`tdd`, `bug-fix`)

Enforce failing-before -> minimal fix -> passing-after regression discipline (`Fix Root Causes`, `Test Behavior, Not Implementation`).

## Steps

1. **Reproduce first**: write or run a minimal test/script that fails for the exact expected reason before touching production logic. Record the failing output.
2. **Trace to root cause**: find the first wrong state transition or boundary decision rather than patching downstream symptoms.
3. **Apply minimal fix**: make the smallest clean change that fixes the class of bug (`Laziness Protocol`).
4. **Verify green**: re-run the reproduction test and the broader test suite. Report both the before-fix failure and after-fix pass outputs verbatim (or label `UNPROVEN AT RUNTIME` if blocked).
