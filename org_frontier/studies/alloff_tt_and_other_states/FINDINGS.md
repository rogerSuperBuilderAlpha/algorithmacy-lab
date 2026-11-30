# All-off of (3,2,1,1,1) jumps at the usual place; the two one-light-off states did not jump (2 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of all-off of (3,2,1,1,1), quota 5, and of one-light-off of (2,2,1,1) and of (2,2,2,1,1). Hypotheses committed first (`76a4d621f5890981a1dc2d6cfc24a37dc50a4538`), before any Phi for these states.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). A later one-line change, after the first `--write` crashed while formatting a missing jump factor, only fixed that message; the cached Φ values were not recomputed. `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2 supported; H3, H4, H5 refuted (2 of 5).**

| case | rule | state | η | predicted ε* | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|---|
| T15 | (3,2,1,1,1) | 000000 | 0.15 | 0.4935296730 | (0.4935290234, 0.4935300000] | 4.99970 |
| T30 | (3,2,1,1,1) | 000000 | 0.30 | 0.4872127037 | (0.4872119531, 0.4872129297] | 4.99987 |
| FL20 | (2,2,1,1) | 11110 | 0.20 | 0.4857142857 | no MIP-type change in the window | — |
| GL20 | (2,2,2,1,1) | 111110 | 0.20 | 0.4968197880 | (0.4976354297, 0.4976364062] (not the predicted place; scores stay below zero) | — |

- **H1 SUPPORTED.** T15: predicted place 0.4935296730 lies in (0.4935290234, 0.4935300000]; ones-class 0.4751287333 and the three-light joint-cut place 0.4870624973 do not; jump 4.99970 (5 within 2%). Values: 0.000503752 → 0.002518612. MIP just below is a 2-part cut of one light (row 3); just above is the 6-part full partition.
- **H2 SUPPORTED.** T30: predicted place 0.4872127037 lies in (0.4872119531, 0.4872129297]; ones-class 0.4722419929 and the three-light joint-cut place 0.4833893958 do not; jump 4.99987. Values: 0.000928302 → 0.004641391. Same MIP types.
- **H3 REFUTED.** FL20: no MIP-type change in the window. Both ends are a 2-part cut of both light voters (rows 3 and 4), with slightly negative scores (−0.002869983 and −0.002825685).
- **H4 REFUTED.** GL20: a MIP-type change sits in (0.4976354297, 0.4976364062], later than the predicted place 0.4968197880, and the scores stay below zero (−0.000396947 → −0.000000151). Just below is a 2-part cut of both light voters (rows 4 and 5); just above is a 2-part cut of all six rows, not the 6-part full partition.
- **H5 REFUTED.** T15 and T30 match the predicted MIP types, but FL20 has no change in the window and GL20 does not go to the 6-part full partition.

## Limits

- Three rules, four cases.
- Two of the five predictions failed: the one-light-off party-pattern jumps did not appear, in the same spirit as the earlier 11110 failure on (3,1,1,1).
