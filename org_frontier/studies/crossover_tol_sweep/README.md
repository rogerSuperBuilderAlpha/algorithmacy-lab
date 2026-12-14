# crossover_tol_sweep

A pre-registered sweep of the cancel rule's cutoff τ (1e-5, 1e-4, 3e-4, 1e-3; τ = 0 is the plain prediction) for the Padé [4/4] and [5/5] predictions of the crossover η_c, scored for harm and repair on 502 crossovers with new (hub, η_c) values (of 4466 from 19900 fresh 5-voter pairs). Exact IIT 4.0, PyPhi at 8 roots.
Result: 7 of 9 hypotheses supported, 2 refuted. No cutoff harms any crossover (0 of 4466, up to 1e-3); the [5/5] is within 0.002 at 481 (plain), 495 (1e-4), 497 (3e-4) and 498 (1e-3) of the 502 new ones. Refuted: harm at 1e-3 (none), and the 99% level at τ = 1e-4 (98.61%).

- `hypotheses.md` — predictions (`57d184d0`, before any code); `seen_1546_1551.json` — the 1417 (hub, η_c) values of #1546 and #1551
- `rules.py`, `pairs.py` — rules as truth tables and pairs (no PyPhi); `expand.py`, `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from crossover_pade55; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_tol_sweep.study --quick` (CI) or `--jobs 2 --write` (full).
