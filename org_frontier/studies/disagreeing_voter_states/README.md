# disagreeing_voter_states

States whose voters disagree (for example hub 0, voters 1 0 0): they have no possible cause (probability exactly 0 under input noise), PyPhi refuses to build them, and — under a labelled counterfactual patch —
the effect side has an onset exactly when the rule gives 0 for the voter pattern, while `sia` returns Φ = 0 because it stops at the first zero partition. Tested on the 8 rules with n ≤ 4 (168 states).

- `hypotheses.md` — predictions (`f853e25a`; Amendments 1 and 2 `7964d115`)
- `closed.py` — closed forms from #1495 (no PyPhi); `cuts.py` — derived cut list in PyPhi's order (no PyPhi)
- `census.py` — network builder, from #1452
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.disagreeing_voter_states.study --quick` (CI) or `--jobs 2 --write` (full).

