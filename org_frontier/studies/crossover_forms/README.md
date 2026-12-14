# crossover_forms

The log-[2/2] form of the crossover η_c (the switch point ε_∞ stops rising and starts falling when a voter is added), tested on 1173 fresh crossovers at rules and pairs not used before (non-threshold monotone rules, unnested pairs, tied pairs), and why the Padé [4/4] misses. Exact IIT 4.0, PyPhi at 20 roots.
Result: 6 of 11 hypotheses supported, 5 refuted. The log-[2/2] form is within 0.002 of the exact η_c at 1173 of 1173 crossovers (largest error 0.00083); the Padé [4/4] misses 70 (26 are a numerator root cancelled by a denominator root, only 4 have a pole at the crossover); Padé [5/3] of the same coefficients is within 0.002 at 69 of those 70.

- `hypotheses.md` — predictions (`ab448589`, before any code; amendments `ecf97f1c`, `d5902788`)
- `rules.py`, `pairs.py` — rules as truth tables, the fresh rules and pairs (no PyPhi); `expand.py`, `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from crossover_resum; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_forms.study --quick` (CI) or `--jobs 2 --write` (full).
