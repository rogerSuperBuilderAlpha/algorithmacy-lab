# weighted_step_test: does the table-derived step position carry over to weighted rules?

`step_from_tables` derived the up-step position of equal-weight quota rules from the S column of the transition table and confirmed it prospectively. This study tests the weighted generalization written in `derivation.py`: in the all-parties-on state the cheapest single-party output cut belongs to the least pivotal party i\*, giving **ε\* = g(all minus i\*) / (g(all) + g(all minus i\*))**, with g(x) = P(S′ = 1 | parties in state x); the all-off state is the bit-flip dual. Hypotheses, the derivation and six predicted values were committed first (`1cc1919aa7450f04b645f72dd50f5f82914151ab`), before any Φ was computed for these rules.
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states, four parties.

- `hypotheses.md`: six cases, five hypotheses with confidences, a stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: the formulas, computed from the transition table only.
- `run.py`: control, then per case a window finder (ε\* ± 10⁻⁴) and bisection to ≤ 10⁻⁶ recording the minimum-information partition of the state that sets whole Φ. `--quick` is the CI check (the six predictions and a MAJ3 control point); `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `posthoc.py`: not pre-registered, written after F1/F2 showed no whole-Φ step: Φ per state at the window ends. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` lines are the derivation's predictions (fixed before any run), not Φ results. `run.py` itself was written after the hypotheses commit.

```sh
python org_frontier/studies/weighted_step_test/run.py --quick
python org_frontier/studies/weighted_step_test/run.py --write
python org_frontier/studies/weighted_step_test/posthoc.py --write
```
