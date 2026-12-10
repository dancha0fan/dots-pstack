# Project Tasks

AUTO: PAUSED

Branch: `docs/risk-based-review`. Baseline: `a6a036a`.
Handoff: the narrow lookup route avoids full startup; engineering and review retain their repository checks. Status remains read-only and does not resend after a timeout.

| ID | State | Result |
| --- | --- | --- |
| T-001 | done | Compared required startup against targeted reads on two pinned documentation tasks and one simulated resume; added a narrower default without changing write or approval boundaries. |
| T-002 | done | Compared three paired task sets and checked cold handoff using mock receipts. Clarification and result verification wording tightened and passed two fresh-context scenario checks; real long-run and quota gains not proved. |

Gate: `python -X utf8 -B tools/validate.py` and `python -X utf8 -B -m unittest discover -s tests -v` passed. The resume exercise was a mock; no general latency or quota gain was established.
Next: use the targeted route on a real suitable task and record any missing evidence before expanding it.

## Backlog

- No rollout or permission-policy changes in this task.
