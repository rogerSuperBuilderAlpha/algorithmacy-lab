# The step formula for R3 and R4 holds at all three new η, but my pre-registered way of finding the step caught a different crossing at two of them

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm(w, q, η, ε)`. Hypotheses committed first (`4db1be2c26299186cb42e8ad5346c62036b78a77`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: R3 at η = 0.25 bracket (0.4642856, 0.4642862) vs stored (0.4642853, 0.4642859), differences 3×10⁻⁷.
Disclosure: I computed no Φ for R3 or R4 at η = 0.05, 0.12, 0.45 before the hypotheses. The `--quick` points were chosen after the full run (no result affected).

**Scores: H2, H4, H5, H6 supported; H1 and H3 refuted (4 of 6 supported).**

- **H1 REFUTED (η = 0.05).** Formula 0.4884615. The pre-registered bisection ended at (0.4969210, 0.4969216) for both rules, 0.0085 above the formula. 0 of 2 contained.
- **H2 SUPPORTED (η = 0.12).** Formula 0.4757447; bracket (0.4757441, 0.4757447] for R3 and R4: 2 of 2 contained.
- **H3 REFUTED (η = 0.45).** Formula 0.4854839. Bisection ended at (0.4941277, 0.4941283), 0.0086 above the formula. 0 of 2 contained.
- **H4 SUPPORTED.** Ratios of whole Φ at ε* + 0.002 over ε* − 0.002: 1.5820 (η = 0.05), 1.7024 (0.12), 1.3220 (0.45), identical for R3 and R4. 6 of 6 are steps by the 1.3 rule.
- **H5 SUPPORTED.** All 6 go up.
- **H6 SUPPORTED.** R3 equals R4 at all 12 points per rule (to 10⁻⁹).

Why H1 and H3 failed as scored: the pre-registered bisection looked for where whole Φ crosses the geometric mean of its values at ε* ± 0.01. When Φ also has the down-steps of the decay near ε = 0.5 inside that window (η = 0.05 and 0.45 both do: at 0.05 Φ is 0.010253 at ε* + 0.002 and 0.001669 at ε* + 0.01), the crossing found is the decay step, not the up-step. My method could not tell them apart. That is a flaw in my design; the miss is as scored, and it says nothing against the formula itself. H4 passed at the formula's own position, which already pointed to an up-step there.

## Post-hoc (after results.json; not scored)

Scan of R3 whole Φ on ε = 0.400 … 0.499 at step 0.001, each step bisected to 10⁻⁶:

| η | formula ε* | up-step bracket | ratio across the grid pair |
|---|---|---|---|
| 0.05 | 0.4884615 | (0.4884609, 0.4884619] | 1.854 |
| 0.12 | 0.4757447 | (0.4757441, 0.4757451] | 1.864 |
| 0.45 | 0.4854839 | (0.4854834, 0.4854844] | 1.503 |

**The formula's value lies inside the bracket at all three, including η = 0.05 and 0.45 outside the 0.10 … 0.40 range it was fitted on.** That is three out-of-sample hits for a two-parameter fit; but the up-step bracket was read from a scan I designed after the pre-registered method missed, so I call it supported post-hoc, not confirmed prospectively.

- **The decay steps do not depend on η.** The same six down-steps near ε = 0.5 appear at every η, at ε = 0.4935186, 0.4945215, 0.4955264, 0.4965352, 0.4975498, 0.498585, with ratios 0.853, 0.829, 0.796, 0.746, 0.663, 0.498 (brackets 10⁻⁶ wide, identical to 7 places across the three η).
- **One unexplained extra step at η = 0.45:** ε = 0.4896025 (bracket 10⁻⁶ wide), ratio 1.205; no such step at η = 0.05 or 0.12.

## Limits

Three η, two rules (R3 and R4 equal everywhere tested), flip noise ε only; the formula has no mechanism; pre-registered scoring caught the wrong crossing at two of three η.

## Reproduce

`python org_frontier/studies/r3r4_formula_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
