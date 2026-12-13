# cut_tie_structure

Derives which cuts tie just below the input-noise onset (relabelled equivalent voters, and voter → voter entries that count in
the severed total though no such connection exists), predicts the tie set size for every rule and which tied cut PyPhi
returns, and tests both against PyPhi for the 13 rules of #1480 (up to five voters) and six hold-out rules.

- `hypotheses.md` — predictions (`4311c0ef`)
- `predict.py` — tie set from the rule alone (no PyPhi)
- `cuts.py` — derived cut list in PyPhi's order, float per-cut φ (no PyPhi)
- `derive.py`, `census.py` — from #1480 / #1452
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.cut_tie_structure.study --quick` (CI) or `--jobs 2 --write` (full).

