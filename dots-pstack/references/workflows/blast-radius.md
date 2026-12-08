# Blast-Radius Analysis (`blast-radius`)

Trace non-obvious downstream breakage outside the diff before merging or deploying (`Prove It Works`).

## Steps

1. **Map callers & shared contracts**: search for every caller, consumer, schema, config key, and doc reference touching the modified interface.
2. **Classify certainty along the ladder**:
   - **Verified Runtime**: proven by running the downstream caller or integration test in Cloud Computer / local bridge.
   - **Verified Static**: proven by exact call-graph / schema / type trace.
   - **Unverified Runtime**: external system or credential blocked runtime execution (label explicitly).
3. **Prove the load-bearing safety fact**: write and run the smallest check proving that existing callers still uphold their invariants (or list the exact callers that must be migrated in the same wave).
