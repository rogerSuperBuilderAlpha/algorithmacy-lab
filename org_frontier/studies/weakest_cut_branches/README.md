# weakest_cut_branches

The weakest cut has two kinds, and a two-branch rule picks between them. Exact IIT 4.0, 8 rules, n ≤ 4, 168 disagreeing states, per-voter reliability ε_j on new vectors, every partition scored by PyPhi at 1,796 cut points (6 rules).
Result: 7 of 8 pre-registered hypotheses supported, H6 refuted. Φ is the smaller (normalized) of branch A (the hub's links to the most reliable disagreeing voters, #1511) and branch B (inputs from a set M of voters to the hub, value V_0 times a number with no ε_j): it equals PyPhi's true minimum at 1,782 of 1,782 cut points and 24,580 of 24,580 derived combinations, and at #1511's 14 misses. The winner switches at a computed e*; PyPhi switches there at all 32 crossings. B can win with a disagreeing voter as reliable as ε_j = 0.22 (predicted ≥ 0.25).

- `hypotheses.md` — predictions (`ea2980d5`, before any code)
- `derive.py` — the derivation: TPM builder, per-cut values, derived partition list, branch A and branch B, two-branch rule, crossings (no PyPhi); `cuts.py` — derived cut list in PyPhi's order, copied from #1511 (no PyPhi)
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.weakest_cut_branches.study --quick` (CI) or `--jobs 2 --write` (full).

