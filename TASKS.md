# Project Tasks

AUTO: PAUSED

Branch: `docs/wait-clarify`. Baseline: `97093a3`.
Handoff: the narrow lookup route avoids full startup; engineering and review retain their repository checks. Status remains read-only and does not resend after a timeout.

| ID | State | Result |
| --- | --- | --- |
| T-001 | done | Compared required startup against targeted reads on two pinned documentation tasks and one simulated resume; added a narrower default without changing write or approval boundaries. |
| T-002 | done | Compared three paired task sets and checked cold handoff using mock receipts. Clarification and result verification wording tightened and passed two fresh-context scenario checks; real long-run and quota gains not proved. |

| T-003 | done | Added explicit wait/doit shortcuts and their approval, non-trigger and in-flight boundaries. Checked static routing and contracts locally. |
| T-004 | done | Fresh-session behavior checks: wait, standalone doit, and an incidental mention all passed against be1e175. |

Gate: `python -X utf8 -B tools/validate.py` and `python -X utf8 -B -m unittest discover -s tests -v` passed. The resume exercise was a mock; no general latency or quota gain was established.
Behavior gate: on 2026-12-12, three fresh local Codex CLI sessions explicitly loaded the committed instructions and sharpen workflow. All completed with exit code 0: explicit wait returned the goal, path and acceptance, withheld the deliverable and waited; standalone doit returned the exact ordered deduplication array; incidental 等等 returned the requested 清单收到 without pausing. This was text-only; default installed entry discovery and real in-flight processes were not tested.

Next: distribute only after approval and verify the actual installed entry if needed. Auto-run remains paused.

## Backlog

- No rollout or permission-policy changes in this task.
