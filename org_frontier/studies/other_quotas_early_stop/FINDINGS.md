# The 4ε(1 − ε) family still holds at quotas 3 and 5; the walk does not always stop on a family cut (4 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11110 of (3,1,1,1) at quotas 3 and 5. Hypotheses committed first (`5cec69ede88fa88856918e058a1fcc55594b485e`), before any Phi at these quotas. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, family and isolate comparisons, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the case list and family positions only; no sia).

**Scores: H1, H2, H3, H4 supported; H5 refuted (4 of 5).**

| case | quota | η | ε | stop | Φ | family ratios | isolate 151 nphi | isolate 152 nphi | true-min position (nphi) |
|---|---|---|---|---|---|---|---|---|---|
| Q3a | 3 | 0.15 | 0.470 | 4 | −0.000283469647 | 0.9964 | −0.001056515535 | −0.001307726165 | 152 (−0.001307726165) |
| Q3b | 3 | 0.15 | 0.490 | 4 | −0.000243043376 | 0.9996 | −0.000905843377 | −0.000396628504 | 151 (−0.000905843377) |
| Q3c | 3 | 0.30 | 0.470 | 23 | −0.000950861850 | 0.9964 | −0.000820585197 | −0.001114480885 | 152 (−0.001114480885) |
| Q3d | 3 | 0.30 | 0.490 | 23 | −0.000815257212 | 0.9996 | −0.000703559617 | −0.000338017926 | 151 (−0.000703559617) |
| Q5a | 5 | 0.15 | 0.470 | 24 | −0.000581327898 | 0.9964 | −0.002041427853 | −0.002493410670 | 152 (−0.002493410670) |
| Q5b | 5 | 0.15 | 0.490 | 24 | −0.000059904329 | 0.9996 | −0.001750295039 | −0.000756242225 | 151 (−0.001750295039) |
| Q5c | 5 | 0.30 | 0.470 | 24 | −0.000399608887 | 0.9964 | −0.001568704063 | −0.001713988039 | 152 (−0.001713988039) |
| Q5d | 5 | 0.30 | 0.490 | 24 | −0.000041178657 | 0.9996 | −0.001344987498 | −0.000519846227 | 151 (−0.001344987498) |

- **H1 SUPPORTED.** In all eight cases, all six family cuts at positions 24, 171, 280, 203, 412, and 511 have cause-side ratio 4ε(1 − ε) to within 10^{-9}.
- **H2 SUPPORTED.** In all eight cases, `sia` stops at a cut with Φ < 0.
- **H3 SUPPORTED.** In all eight cases, a later isolate of the off light (position 151 or 152) is cheaper than the reported cut.
- **H4 SUPPORTED.** In all eight cases, the unique minimum normalized score among the 1,061 cuts is position 151 or position 152.
- **H5 REFUTED.** The stop cut is a six-one two-part of the family (position 24) in all four quota-5 cases, but not at quota 3. At quota 3 and η = 0.15, the walk stops at position 4, the 2-part `{0,1} | {2,3,4}` with rows [2, 3, 4] (a joint cut of the three lights). At quota 3 and η = 0.30, it stops at position 23, the 2-part `{0,1,2} | {3,4}` with rows [3, 4] (a joint cut of the two lights). Neither is in the six-one family.

## Post-hoc (not scored)

The family keeps the formula at both neighboring quotas even when the walk stops earlier at a different cut, the same pattern already seen on F1 at quota 4. At quota 3 the earlier stop cut's cause-side ratio is not 4ε(1 − ε): it was about 1.08445 at η = 0.15 (both ε) and about 1.06698 at η = 0.30 (both ε).

## Limits

- One rule, one state, two new quotas, eight points.
- The usual quota 4 was not re-scored.
- The stop-cut type failed at quota 3, so that claim does not generalize across quotas.
