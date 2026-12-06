# weighted_state_step: bisect the hidden step of (3,1,1,1) q=4 in the all-on state

In #1179 the weighted rule (3,1,1,1) with quota 4 showed no step in whole Φ at the table-derived position ε\* = g(all minus i\*) / (g(all) + g(all minus i\*)), but a post-hoc per-state look suggested the all-on state does step there. This study bisects that per-state step at η = 0.30 (already seen to step within the window) and tests it at two new η, 0.15 and 0.40, and checks the two other states that rose in the post-hoc look. Hypotheses and the predictions were committed first (`aba8c3e9c3538f0bbb76d70441d7e84cd7c33619`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, per-state Φ from a single `sia` call (the derivation is `weighted_step_test/derivation.py`).

- `hypotheses.md`: cases, five hypotheses with confidences, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `run.py`: control, per-state window finder (ε\* ± 10⁻⁴), bisection to ≤ 10⁻⁶, partition type, whole Φ at the bracket ends. `--quick` is the CI check (the five predictions and a MAJ3 control point); `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `posthoc.py`: not pre-registered: which state sets whole Φ at each bracket end. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` lines are the derivation's predictions, not Φ results. `run.py` was written after the hypotheses commit. The G1 position is not fully prospective: I had already seen the step inside the ±10⁻⁴ window.

```sh
python org_frontier/studies/weighted_state_step/run.py --quick
python org_frontier/studies/weighted_state_step/run.py --write
python org_frontier/studies/weighted_state_step/posthoc.py --write
```
