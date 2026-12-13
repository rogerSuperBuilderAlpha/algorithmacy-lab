# noisy_voter_states

Noisy voters: each voter's copy of the hub is flipped with probability ε, so the states whose voters disagree (for example hub 0, voters 1 0 0) become reachable and PyPhi builds them with no patch.
Predicted and then measured with exact IIT 4.0 (8 rules, n ≤ 4, 168 disagreeing states, every partition scored by PyPhi): the effect side (specified state, ii, onset) connects continuously to #1502 as ε → 0; the cause side does not vanish, and Φ is negative at every disagreeing state, diverging like μ·π*·log2(2ε); PyPhi's `sia` reports a different value from the true minimum at 246 of 248 disagreeing points.

- `hypotheses.md` — predictions (`c3df11f1`; Amendment 1 `d0a6326d`, before any run)
- `derive.py` — the derivation: TPM builder, effect and cause sides, per-cut values, derived partition list, closed-form weakest cut (no PyPhi); `cuts.py` — derived cut list in PyPhi's order, copied from #1502 (no PyPhi)
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.noisy_voter_states.study --quick` (CI) or `--jobs 2 --write` (full).

