# PyPhi 4.0 (`b78d0e342`) Invariant, Correctness, and Performance Audit

Pre-registered empirical audit of 8 upstream bugs, invariance failures, packaging blockers, ergonomics issues, and performance bottlenecks inside exact IIT-4.0 PyPhi (`b78d0e342`) across 132 deterministic and stochastic 3-, 4-, and 5-node organizational TPMs.

## Files

- `hypotheses.md` — Pre-registered hypotheses (`H1a`–`H8b`), benchmark suite specification, and pass/fail criteria (locked as Commit 1 before running any study code).
- `study.py` — Self-contained, deterministic audit harness (`seed = 20261217`, `--jobs 2`, `--quick` for CI).
- `FINDINGS.md` — Complete empirical verdicts (11 supported, 3 informative refutations), minimal reproducers (<=15 lines), and exact proposed upstream diffs.
- `BACKLOG.md` — Follow-up upstream PR submission checklist and next-stage audit ideas.
- `results/audit_summary.json` — Full machine-readable audit metrics and verdicts.
- `results/upstream_pr_candidates.json` — Ranked list of 8 PR-ready upstream PyPhi candidates with reproducers and diffs.
- `results/audit_details.csv` — Per-form / per-state audit rows.

## Environment Disclosure

Runs use `/workspace/obgs-venv/bin/python` (Python 3.13.5) with PyPhi pinned at `b78d0e342` and a one-file stub `graphillion.py` that raises `RuntimeError` if `setset` is ever instantiated (directly verifying Audit 6).
