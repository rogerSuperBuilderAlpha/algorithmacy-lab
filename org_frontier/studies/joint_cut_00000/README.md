# joint_cut_00000: where the all-off state jumps from a joint cut of the three light voters

A closed formula, read from the transition table, for the step of state 00000 on the rule (3,1,1,1), quota 4. The cheapest cut in the zeros-class windows of #1197 was already a joint cut of the three weight-1 parties. This study tests the predicted later jump to the full split, at η = 0.10, 0.15, 0.20 and 0.40. The raw jump factor is 4/3, not 4. Hypotheses were committed first (`829f9662d1667b634eeffe7d5261b57b08affbc8`). Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the derivation, four cases, five hypotheses, the stop-as-written control.
- `derivation.py`: table-only solver (no sia).
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/joint_cut_00000/derivation.py
python org_frontier/studies/joint_cut_00000/run.py --quick
python org_frontier/studies/joint_cut_00000/run.py --write
```
