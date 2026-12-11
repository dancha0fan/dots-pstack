# Project Tasks

AUTO: PAUSED

Branch: `docs/wait-clarify`. Baseline: `97093a3`.
Handoff: the narrow lookup route avoids full startup; engineering and review retain their repository checks. Status remains read-only and does not resend after a timeout.

| ID | State | Result |
| --- | --- | --- |
| T-001 | done | Compared required startup against targeted reads on two pinned documentation tasks and one simulated resume; added a narrower default without changing write or approval boundaries. |
| T-002 | done | Compared three paired task sets and checked cold handoff using mock receipts. Clarification and result verification wording tightened and passed two fresh-context scenario checks; real long-run and quota gains not proved. |

| T-003 | done | Added explicit wait/doit shortcuts and their approval, non-trigger and in-flight boundaries. Checked static routing and contracts locally. |

Gate: `python -X utf8 -B tools/validate.py` and `python -X utf8 -B -m unittest discover -s tests -v` passed. The resume exercise was a mock; no general latency or quota gain was established.
Next: load this revision in a fresh opted-in session to verify natural-language trigger behavior before distributing it. Auto-run remains paused.

## Backlog

- No rollout or permission-policy changes in this task.
