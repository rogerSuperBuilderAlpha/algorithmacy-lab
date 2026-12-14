# fifth_voter_sign

When does adding a fifth voter lower or raise the switch point ε_∞? Exact criterion ε_∞(n + 1) < ε_∞(n) ⇔ G_{n+1} > G_n (G_n = −n κ_a), the small-η and near-½ limits for k-of-n rules, and one sign change over η. Also the two re-tests of #1528's slips (n = 2 binomial form; threshold scan to ½). Exact IIT 4.0, 19 rules, 20 fresh η values, PyPhi at 12 roots.
Result: 7 of 8 supported, 1 refuted. For a dissenting 0 among 1s a fifth voter raises ε_∞ at small η and lowers it above η_c (0.4239 hub 0, 0.3369 hub 1 for 2of4 → 2of5); for a dissenting 1 among 0s it always lowers it. H5 (the near-½ limit) holds in sign (28 of 28) but not in size (26 of 38 rows within 15%).

- `hypotheses.md` — predictions (`0436aaea`, before any code)
- `derive.py`, `cuts.py` — derivation copied from #1528 (no PyPhi); `study.py` — the closed forms and the PyPhi checks
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.fifth_voter_sign.study --quick` (CI) or `--jobs 2 --write` (full).
