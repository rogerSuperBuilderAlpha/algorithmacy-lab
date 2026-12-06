# Four-party majority steps up at ε = 0.416667 (η = 0.25) and 0.421739 (η = 0.30), earlier than both three- and five-party majority; the pre-registered "between MAJ3 and MAJ5" guess is refuted

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`. Hypotheses committed first (`15aceb0a0111304c5ce4bc55d8d9e11c258aa5eb`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: MAJ3 whole Φ at η = 0.25, ε = 0.43 is 0.025077 (stored 0.025077).
Disclosure: I computed no MAJ4 Φ at these parameters before the hypotheses (one timing run of 7.7 s, value discarded).

**Scores: H1, H5, H6 supported; H2, H3, H4 refuted (3 of 6 supported).**

| η | first up-step bracket (width ≤ 10⁻⁶) | grid-pair ratio | MAJ3 ε* | MAJ5 ε* |
|---|---|---|---|---|
| 0.25 | (0.4166663, 0.4166669] | 3.896 | 0.4375 | (0.4687494, 0.4687502] |
| 0.30 | (0.4217389, 0.4217395] | 3.896 | 0.44 | (0.4662500, 0.4662512] |

- **H1 SUPPORTED.** At least one up-step at ε ≤ 0.480 at both η.
- **H2 REFUTED.** η = 0.25 has one up-step at ε ≤ 0.480 but η = 0.30 has two: a second at (0.4784857, 0.4784863], ratio 1.229. (At η = 0.25 a second up-step exists just above the 0.480 scoring cutoff, at (0.4807690, 0.4807697], ratio 1.106; not scored.)
- **H3 REFUTED, H4 REFUTED.** I predicted MAJ4's step would sit between MAJ3's and MAJ5's. It sits below both (0.41667 < 0.4375 at η = 0.25; 0.42174 < 0.44 at η = 0.30). So the step position is not monotone in the number of voters, 0.41667 (n = 4) < 0.4375 (n = 3) < 0.46875 (n = 5).
- **H5 SUPPORTED.** Quota 2 (the bit-flip dual of quota 3) equals quota 3 at all 44 compared points, largest difference 5.1×10⁻¹⁶.
- **H6 SUPPORTED.** Whole Φ falls from ε = 0.4000 to 0.4975: 0.021279 → 0.001742 at η = 0.25, 0.017719 → 0.001682 at η = 0.30.

## Post-hoc (after results.json; not scored)

- The divisor D = η(1−2η)/(0.5−ε) implied by the first MAJ4 up-step is 1.5000 at η = 0.25 and 1.5333 at η = 0.30 (0.5−ε = 0.083333 and 0.078261). At η = 0.25 the bracket contains 5/12 = 0.416667, i.e. 0.5 − ε* = 1/12 within 10⁻⁶. For comparison MAJ3's D is 2 and the MAJ5 values are 4.0 (η = 0.25) and 3.556 (η = 0.30), so D is not a simple function of n. No formula claimed.
- The grid-pair ratio of the first MAJ4 up-step is the same at the two η, 3.896 (3.8956 and 3.8959). I do not know why.

## Limits

One rule (weights (1,1,1,1), quota 3), two η, a 0.0025 grid with an up-step threshold of 1.05 (a smaller up-step would be missed), ε ≥ 0.4 only; no mechanism for any step position.

## Reproduce

`python org_frontier/studies/maj4_boundary_scan/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
