# cut_normalization_derivation

Derives the IIT 4.0 system-partition list (`SET_UNI/BI`) and each cut's normalization factor (1 / number of severed
connections) in code with no PyPhi call, shows they equal PyPhi's for 3 to 6 nodes, and uses them to pick the weakest cut at
the input-noise onset for all 13 rules of #1480 (up to five voters) without PyPhi's partition list.

- `hypotheses.md` — predictions and call rules (`c34088e1`; Amendments `47c98935`, `75606436`)
- `cuts.py` — partition enumeration, normalization, float per-cut φ (no PyPhi)
- `derive.py` — exact-polynomial derivation from #1478/#1480 (used by control C2)
- `census.py` — network builder, from #1452
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.cut_normalization_derivation.study --quick` (CI, under 20 s) or
`--jobs 2 --write` (full, 53 s).

