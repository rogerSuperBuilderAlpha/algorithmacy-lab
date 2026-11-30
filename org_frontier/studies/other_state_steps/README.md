# other_state_steps: do other states of (3,1,1,1) q=4 share the table-derived step?

In #1181 the all-on state of the weighted rule (3,1,1,1) with quota 4 stepped at the ones-class table position at three η, and states 01111 and 10000 shared that step at η = 0.30. This study tests 01111 at two new η, tests 10000 at η = 0.40 (ones-class) and at η = 0.15 (ones-class, already seen nearly flat, and zeros-class, new), and tests the all-off state 00000 at the zeros-class position at three η. Hypotheses and the predictions were committed first (`edb5bd4381381881696374bd8055a95821fb2a0e`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, per-state Φ from a single `sia` call (the derivation is `weighted_step_test/derivation.py`).

- `hypotheses.md`: cases, five hypotheses with confidences, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `run.py`: control, per-state window finder (ε\* ± 10⁻⁴), bisection to ≤ 10⁻⁶, partition type. `--quick` is the CI check (the eight predictions and a MAJ3 control point); `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` lines are the derivation's predictions and a previously known MAJ3 control point, not new experimental Φ results. `run.py` was written after the hypotheses commit. H3 is not fully prospective (see hypotheses.md). H4 and H5 use the exploratory zeros-class formula.

```sh
python org_frontier/studies/other_state_steps/run.py --quick
python org_frontier/studies/other_state_steps/run.py --write
```
