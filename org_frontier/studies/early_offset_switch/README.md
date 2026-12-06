# early_offset_switch: a tight check of where the early jump gives way

The table formula from `early_offset_formula` (#1208) says the jump of states 01111 and 10000 on the rule (3,1,1,1), quota 4, is early below a switch in reading noise and sits at the usual ones-class place above it. This study tests that change at four new η that straddle the two derived switches. Hypotheses were committed first. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the four cases, five hypotheses, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: table-only wrappers around the already-committed solvers (no sia).
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/early_offset_switch/derivation.py
python org_frontier/studies/early_offset_switch/run.py --quick
python org_frontier/studies/early_offset_switch/run.py --write
```
