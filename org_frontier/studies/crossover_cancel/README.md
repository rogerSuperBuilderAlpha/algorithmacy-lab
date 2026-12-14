# crossover_cancel

The rule "drop every Padé [4/4] numerator root within 1e-4 of a denominator root" (T44c) for the crossover η_c, pre-registered and tested on 2515 crossovers of rule pairs of the same size (5 vs 5, 4 vs 4) or 3 vs 5 voters, which no earlier study used. Exact IIT 4.0, PyPhi at 16 roots.
Result: 4 of 8 hypotheses supported, 4 refuted. T44c harms nothing (2299 of 2299 hits kept) and repairs 60 of the 81 cancelled-root misses within 0.002 (50 of 51 at η_c ≥ 0.30, 10 of 30 below); plain [4/4] is within 0.002 at 2299 of 2515, T44c at 2359; the log-[2/2] form at 2515 of 2515 (largest error 0.00022).

- `hypotheses.md` — predictions (`7c305223`, before any code)
- `rules.py`, `pairs.py` — rules as truth tables and pairs (no PyPhi); `expand.py`, `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from crossover_forms; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_cancel.study --quick` (CI) or `--jobs 2 --write` (full).
