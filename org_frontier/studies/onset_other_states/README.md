# onset_other_states

Derives what the specified cause and effect states, their intrinsic information, the input-noise onset and the weakest cut look like from the states A = 1…1, B = (hub 1, voters 0…0) and C = (hub 0, voters 1…1),
and tests them against exact PyPhi for the 13 rules of #1480 (full cut checks for n ≤ 4).

- `hypotheses.md` — predictions (`63f1c8b9`; Amendment 1 `032294b6`)
- `closed.py` — closed forms and the weakest-cut formula (no PyPhi)
- `cuts.py` — derived cut list and float per-cut φ (no PyPhi), from #1490
- `census.py` — network builder, from #1452
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.onset_other_states.study --quick` (CI) or `--jobs 2 --write` (full).

