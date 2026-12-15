# near_half_limit

The next term of the (1 − 2η) expansion of G_n near η = ½, with the f_{s0} correction, tested on 29 fresh rules and 4 fresh η; a sign rule for a fifth voter that also decides tied rules; and closed forms for the crossover η_c. Exact IIT 4.0, PyPhi at 6 roots.
Result: 8 of 11 supported, 3 refuted. G_n ≈ (δ P_d/ln2)(1 + c_1 δ), δ = 1 − 2η, is within 5% at 750 of 750 rows (η 0.49–0.499; the old limit was off by up to 19.7%) and gives the sign of G_5 − G_4 at 452 of 452 pair rows, 140 of them tied. Refuted: the bound (c_1 δ)² (fails where |c_1| < 1) and both closed forms for η_c (they hold only for η_c ≳ 0.40).

- `hypotheses.md` — predictions (`c4446813`, before any code)
- `expand.py` — the expansion (no PyPhi); `derive.py`, `cuts.py`, `lib.py` — copied from #1531; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.near_half_limit.study --quick` (CI) or `--jobs 2 --write` (full).
