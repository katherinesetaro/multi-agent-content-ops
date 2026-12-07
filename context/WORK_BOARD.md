# WORK BOARD (template): one row per scheduled job per day

Written by each scheduled run (its own row, at start and at end) and by the watchdog run.

Rules:
- Status is one of: IN PROGRESS / STAGED / HELD (reason) / MISSING / NOT DUE / PAUSED / POSTED.
- Update your row in place; never add a second row for the same job and day.
- Keep only the last 7 days; history goes to the watchdog log.
- PROOF = the file that proves delivery. No proof = not done.
- REPEAT-FAILURE RULE: a topic or product shown HELD may not be rebuilt the next day. Pick a different one and write "changed: <what>".
- The watchdog reports; it does not restart failed runs (cost rule).

| Date | Job | Status | Topic / product | Proof | Notes |
|---|---|---|---|---|---|
| 2026-12-03 | daily-short | HELD (script check FAIL x2: claims not in the source) | example-topic | staging/2026-12-03/HELD-example-topic/qa_script_round2.txt | No voice, footage or render spent. Not rebuilt tomorrow. |
| 2026-12-03 | weekly-plan | NOT DUE (Mon only); proof present | week 49 plan | brands/example-brand/weeks/2026-W49/plan.md | Nothing to do. |
