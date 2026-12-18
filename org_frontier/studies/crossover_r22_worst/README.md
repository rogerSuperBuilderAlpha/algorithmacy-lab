# crossover_r22_worst

A pre-registered search for where the log-[2/2] formula for the crossover η_c (the exact polynomial form of G with ln(1 + z) replaced by z(6 + z)/(6 + 4z)) is worst: every crossover of 12241 S55 and 4-vs-5 pairs with η from 0.495 down to 0.10 (3681 crossovers, 884 of them below 0.20). Exact IIT 4.0, PyPhi at 4 roots.
Result: 6 of 8 hypotheses supported, 2 refuted. The largest error is 0.000826 (all 3681 within 0.002); it grows with |z| at the crossover (Spearman 0.796) and peaks at η_c 0.24 to 0.30, not at the edges. Refuted: the error does not keep rising below 0.20 (largest 0.000180), and the mean error there is below that of [0.20, 0.25).

- `hypotheses.md` — predictions (`b9ffef24`, before any code)
- `rules.py`, `pairs.py` — rules as truth tables and pairs (no PyPhi); `expand.py`, `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from crossover_tol_high; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json` (the 200 largest errors); `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_r22_worst.study --quick` (CI) or `--jobs 2 --stride 2 --write` (full).
