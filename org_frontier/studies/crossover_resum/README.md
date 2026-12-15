# crossover_resum

Resummed forms for the crossover η_c at which a further voter stops raising and starts lowering the switch point ε_∞, aimed at η_c below 0.40, and the δ³ term of the near-½ expansion with error bounds fixed in advance. Exact IIT 4.0, 9 new rules, 38 fresh pairs, PyPhi at 20 roots.
Result: 12 of 12 scored hypotheses supported, none refuted; one registered PyPhi set was empty and was replaced by a pre-registered amendment. Replacing only the logarithm of G by its Padé [2/2] approximant, with the exact polynomials otherwise, gives η_c within 0.002 at 10 of 10 fresh crossovers (η_c 0.20–0.41, largest error 0.00015); the order-9 series with Padé [4/4] does the same; Padé [3/3] does not. err(L1) ≤ 80 δ² and err(L2) ≤ 260 δ³ at all 1268 rows.

- `hypotheses.md` — predictions (`984d4271`, before any code; amendment `e64f234d`)
- `expand.py` — the expansion and resummed forms (no PyPhi); `derive.py`, `cuts.py`, `lib.py`, `nhl.py` — copied from #1534; `study.py` — the tests
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.crossover_resum.study --quick` (CI) or `--jobs 2 --write` (full).
