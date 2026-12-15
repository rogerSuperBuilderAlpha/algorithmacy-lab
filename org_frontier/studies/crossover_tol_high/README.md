# crossover_tol_high

A pre-registered sweep of the cancel rule's cutoff τ above 1e-3 (3e-3, 1e-2, 3e-2, 1e-1; τ = 0 is the plain prediction) for the Padé [4/4] and [5/5] predictions of the crossover η_c, scored for harm and repair on 737 crossovers with new (hub, η_c) values (of 1303 from 5668 unnested 3-, 4- and 5-voter pairs). Exact IIT 4.0, PyPhi at 8 roots.
Result: 7 of 9 hypotheses supported, 2 refuted. The rule harms nothing up to τ = 1e-2; the [5/5] first harms at 3e-2 (4 rows) and the [4/4] at 1e-1; the [5/5] is within 0.002 at 715 (plain), 734 (1e-3 to 1e-2), 730 (3e-2) and 718 (1e-1) of the 737. Refuted: harm at 1e-2 (none) and the 2% level at 1e-1 (1.90%).

- `hypotheses.md` — predictions (`48717e99`, before any code); `seen_prior.json` — the 1734 (hub, η_c) values of #1546, #1551 and the unpublished tol sweep
- `rules.py`, `pairs.py` — rules as truth tables and pairs (no PyPhi); `expand.py`, `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from crossover_tol_sweep; `study.py` — the tests; `harm_gaps.py` — the true root's pole distance at each harm
- `results/` — `run_output.txt`, `results.json`, `new_crossovers.csv`, `harm_gaps.txt`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_tol_high.study --quick` (CI) or `--jobs 2 --write` (full).
