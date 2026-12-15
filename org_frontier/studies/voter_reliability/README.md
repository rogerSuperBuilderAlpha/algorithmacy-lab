# voter_reliability

Per-voter reliability: voter j copies the hub with its own flip probability ε_j (all ε_j equal is #1506). Exact IIT 4.0, 8 rules, n ≤ 4, 168 disagreeing states, every partition scored by PyPhi at 956 cut points.
Result: 11 of 13 pre-registered hypotheses supported, H8 and H9 refuted. The effect side depends on the ε_j only through Π(1 − ε_j) and Π ε_j/(1 − ε_j); the specified cause is the reliability-weighted majority. Where the closed form holds (942 of 956 points) the weakest cut severs the hub's links to the most reliable disagreeing voters. At 14 points, all with a disagreeing voter of ε_j ≥ 0.3 beside much more reliable ones, the weakest cut instead severs inputs from voters to the hub, and its negative value comes from the effect side.

- `hypotheses.md` — predictions (`51b64fac`, before any code)
- `derive.py` — the derivation: TPM builder, effect and cause sides, per-cut values, derived partition list, closed-form weakest cut (no PyPhi); `cuts.py` — derived cut list in PyPhi's order, copied from #1506 (no PyPhi)
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.voter_reliability.study --quick` (CI) or `--jobs 2 --write` (full).

