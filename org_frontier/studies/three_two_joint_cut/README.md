# three_two_joint_cut: the all-on joint-cut formula for (3,2,1,1,1), quota 5

A closed formula, read from the transition table, for when the all-on state of (3,2,1,1,1), quota 5, jumps from a joint cut of the three light voters to the full split. It is tested at η = 0.10, 0.15, 0.20 and 0.30. Hypotheses were committed first. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the derivation, four cases, five hypotheses, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: table-only solver (no sia).
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/three_two_joint_cut/derivation.py
python org_frontier/studies/three_two_joint_cut/run.py --quick
python org_frontier/studies/three_two_joint_cut/run.py --write
```
