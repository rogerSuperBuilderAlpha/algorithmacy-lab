# five_voter_branches

The #1518 two-branch rule and the #1523 condition (B wins iff A > κ_a V_0 (1 + e^{−D})) at five voters (N = 6), exact IIT 4.0, 4 rules, fresh ε vectors, every one of PyPhi's 7,896 partitions scored at 72 cut points.
Result: 6 of 6 pre-registered hypotheses supported. Rule and condition match 10,080 of 10,080 derived combinations and PyPhi's true minimum at 72 of 72 cut points; PyPhi switches branch at all 8 predicted roots.

- `hypotheses.md` — predictions (`e0add250`, before any code)
- `derive.py` — derivation, condition, fresh vectors (no PyPhi); `cuts.py` — derived cut list (copied from #1523)
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.five_voter_branches.study --quick` (CI) or `--jobs 2 --write` (full).

