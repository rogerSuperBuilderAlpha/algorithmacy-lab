# other_states_near_switch: all-off and one-missing-voter, near the early-jump switches

The all-off joint-cut formula from `joint_cut_00000` (#1211) is tested at two new reading-noise values near the early-offset switches of `early_offset_switch` (#1255). A second starting state, 11110 (everyone on except one light voter), is tested with the ones-class ratio written for that state's party pattern, at η = 0.17 and η = 0.18. Hypotheses were committed first. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the four cases, five hypotheses, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: table-only (no sia). All-off reuses the already-committed solver.
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/other_states_near_switch/derivation.py
python org_frontier/studies/other_states_near_switch/run.py --quick
python org_frontier/studies/other_states_near_switch/run.py --write
```
