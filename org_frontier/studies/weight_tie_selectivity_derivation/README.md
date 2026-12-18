# weight_tie_selectivity_derivation

Derives the #1473 (2,1,1) swap formulas, including the 1/3 and 1/5 selectivity factors, from the rule and the
IIT 4.0 definitions with exact polynomial arithmetic and no PyPhi call (`derive.py`); checks them against exact
PyPhi; applies the same derivation to (2,1,1,1) q2.

- `hypotheses.md` — predictions and call rules (committed first, `5113c403`)
- `derive.py` — the derivation (no PyPhi)
- `study.py` — checks against PyPhi, four-party formulas, dense no-swap grid
- `census.py` — copied unchanged from #1452 (network builder)
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.weight_tie_selectivity_derivation.study --quick` (CI, a few
seconds) or `--jobs 2 --write` (full, 32 s).

