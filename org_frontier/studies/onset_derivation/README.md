# onset_derivation

Derives #1476's input-noise onset equation from the IIT 4.0 effect-side definitions (exact polynomials, no PyPhi
fitting) and shows where its "+1" comes from: the voters all copy S, so together they carry one bit in the
unconstrained repertoire. Reproduces #1476's η* for all 13 rules.

- `hypotheses.md` — predictions and call rules (committed first, `0cd36679`; Amendment 1 `541e7bc0`)
- `derive.py` — the derivation, copied from #1478 (no PyPhi)
- `study.py` — symbolic terms, roots, PyPhi checks
- `census.py` — network builder, copied from #1452
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.onset_derivation.study --quick` (CI, about 2 s) or
`--jobs 2 --write` (full, 6 s).

