# crossover_pade55

The cancel rule ("drop every Padé numerator root within 1e-4 of a denominator root") with the Padé [5/5] of the order-11 series (T55c) for the crossover η_c, pre-registered and tested on the 156 remaining misses of #1546 (M) and on 2165 crossovers of fresh 5-voter pairs (F). Exact IIT 4.0, PyPhi at 8 roots.
Result: 7 of 9 hypotheses supported, 2 refuted. T55c is within 0.002 at 140 of the 156 misses (89.7%) and at 2153 of 2165 crossovers of F (99.45%; T44c 2024); below η_c 0.25 it misses 12 of 417 against 126. Refuted: it is not better than T44c on 90% of M rows (89.5%), and it harms one function pair (a zero and a pole 2.7e-4 apart are not cancelled).

- `hypotheses.md` — predictions (`518f30f4`, before any code); `misses_1546.json`, `seen_1546.json` — the 156 misses and the 1094 (hub, η_c) values of #1546
- `rules.py`, `pairs.py` — rules as truth tables and pairs (no PyPhi); `expand.py`, `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from crossover_cancel; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_pade55.study --quick` (CI) or `--jobs 2 --write` (full).
