# The R3/R4 step formula holds prospectively at η = 0.03, 0.07, 0.33 and 0.49 once the finder only looks for up-steps; two η also show a second, unexplained up-step

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`. Hypotheses and finder method committed first (`d8127f129b4ab7c9927589f686d5256a3e8b40f8`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: the finder at η = 0.25 found the up-step with bracket (0.4642852, 0.4642861), within 2×10⁻⁶ of the stored (0.4642856, 0.4642862) at both ends.
Disclosure: I computed no R3 or R4 Φ at η = 0.03, 0.07, 0.33, 0.49 before the hypotheses. η = 0.35 was replaced by 0.33 beforehand (0.35 was a fitting point).

**Scores: H1, H2, H3, H4, H6 supported; H5 refuted (5 of 6 supported).**

| η | formula ε* | up-step bracket (width ≤ 10⁻⁶) | grid-pair ratio |
|---|---|---|---|
| 0.03 | 0.4928426 | (0.4928418, 0.4928428] | 1.924 |
| 0.07 | 0.4844041 | (0.4844033, 0.4844043] | 1.920 |
| 0.33 | 0.4664072 | (0.4664063, 0.4664072] | 1.693 |
| 0.49 | 0.4967550 | (0.4967549, 0.4967559] | 1.396 |

- **H1 to H4 SUPPORTED.** The formula's value lies inside an up-step bracket at all four η, including η = 0.49 where ε* = 0.496755 sits among the decay steps (I had flagged this one as low confidence).
- **H5 REFUTED.** At η = 0.03 and 0.07 there is exactly one up-step, but at η = 0.33 there are two: a second up-step at (0.4779121, 0.4779131], ratio 1.293.
- **H6 SUPPORTED.** R3 and R4 agree at all 92 compared points, largest difference 1.3×10⁻¹⁶.

## Post-hoc (after results.json; not scored)

- **Second up-steps** (ratio 1.06 to 1.29): η = 0.25 at (0.4765127, 0.4765137] (ratio 1.237; found by the control run, not scored), η = 0.33 at (0.4779121, 0.4779131], η = 0.49 at (0.4975898, 0.4975908] (ratio 1.064; with the earlier η = 0.45 step at 0.4896025 from `r3r4_formula_test`). The divisor D = η(1−2η)/(0.5−ε) these imply is 5.322 (η = 0.25), 5.080 (0.33), 4.067 (0.49), no simple copy of 4 − 2η. No formula for them yet.
- For the first up-steps the implied divisor equals 4 − 2η to four decimals at all five η tested here (3.9398, 3.8599, 3.5, 3.34, 3.0204 against 3.94, 3.86, 3.5, 3.34, 3.02).

## Limits

R3 and R4 only, flip noise ε only, grid step 0.0005 with an up-step threshold of 1.05 (a smaller up-step would be missed), four η plus the control; no mechanism for either formula.

## Reproduce

`python org_frontier/studies/r3r4_upstep_finder/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
