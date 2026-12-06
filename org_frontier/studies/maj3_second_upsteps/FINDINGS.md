# Three-party majority has exactly one up-step, at 0.5 − η(1−2η)/2, and it is a factor of 3 to four decimals

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`. Hypotheses committed first (`fdf96a140df4c48d0180507bebf45a13db72e273`).
Results: `results/results.json`. Control passed: MAJ3 at η = 0.25 gives 0.025077 at ε = 0.43 and 0.062869 at ε = 0.445 (each within 10⁻⁶ of the stored values).
Disclosure: before the run I had looked inside one MAJ3 system (η = 0.25, ε = 0.43 and 0.44) and derived that the step is where two one-party cuts score the same and that the jump factor is n = 3 (see `hypotheses.md`); H3 comes from that. I computed no whole Φ at the five η before the hypotheses.

**Scores: H1, H2, H3 supported (3 of 3).**

| η | formula ε* | first up-step bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|
| 0.08 | 0.46640 | (0.4663995, 0.4664001] | 2.99998 |
| 0.18 | 0.44240 | (0.4423999, 0.4424005] | 2.99997 |
| 0.27 | 0.43790 | (0.4378998, 0.4379004] | 2.99998 |
| 0.38 | 0.45440 | (0.4543994, 0.4544000] | 2.99999 |
| 0.44 | 0.47360 | (0.4735999, 0.4736005] | 2.99994 |

- **H1 SUPPORTED.** The formula's value lies inside the first up-step bracket at all five η, none of which I had computed for MAJ3.
- **H2 SUPPORTED.** Exactly one up-step in ε = 0.4000 … 0.4975 at each η. MAJ3 has no second up-step (unlike MAJ4 and R3/R4) on this grid, at the 1.05 threshold.
- **H3 SUPPORTED.** The whole-Φ ratio across each 10⁻⁶ bracket is 3 to within 6×10⁻⁵ (2.99994 to 2.99999), far inside the 3% I allowed.

## Limits

MAJ3 only, five η, a 0.0025 grid with an up-step threshold of 1.05 (a smaller or narrower up-step would be missed), ε ≥ 0.4 only. The absence of a second up-step is shown on this grid, not proved; the self-duality reason in `hypotheses.md` is a guess I did not test.

## Reproduce

`python org_frontier/studies/maj3_second_upsteps/run.py --quick`, then `run.py --write`.
