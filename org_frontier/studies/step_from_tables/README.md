# step_from_tables: read the up-step position off the transition table, then test it at settings nobody had computed

A derivation, not a fit. For n equal-weight parties with quota q, take g_k = P(S′ = 1 | k parties on) from the table. In the all-parties-on state the minimum-information partition switches from "cut one party's outputs" to the tie class that contains the full partition where 2(1−ε) = g_n / g′ with g′ = (g_n + g_{n−1})/2, so **ε\* = g_{n−1} / (g_n + g_{n−1})**; the all-parties-off state is the bit-flip dual: **ε\* = (1−g_1) / ((1−g_0) + (1−g_1))**. Hypotheses (with the derivation and seven predicted values) committed first (`7c4ba664bd4783cb384f1513a53a7602b48094dd`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md`: the derivation, the seven predicted ε\*, six hypotheses, a stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: the formulas, computed from the transition table only (`python org_frontier/studies/step_from_tables/derivation.py`).
- `run.py`: control, then for each case a window finder (ε\* ± 10⁻⁴) and bisection to ≤ 10⁻⁶, recording the minimum-information partition of the state that sets whole Φ. `--quick` is the CI check (the seven predictions and a MAJ3 control point); `--write` writes `results/results.json`. Every Φ value is cached under `/workspace/votes_scratch/cache/`, so an interrupted run resumes.
- `posthoc.py`: not pre-registered: the derivation against all eight earlier brackets (retrodiction) and a forced bisection of case C1. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` lines are the derivation's predictions (fixed before any run), not Φ results.

```sh
python org_frontier/studies/step_from_tables/run.py --quick
python org_frontier/studies/step_from_tables/run.py --write
python org_frontier/studies/step_from_tables/posthoc.py --write
```
