# The all-off joint-cut formula held near both switches; the one-missing-voter place did not (2 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of states 00000 and 11110 on (3,1,1,1), quota 4. Hypotheses committed first (`592f62e93a4644744c5bb2fe54f261cec2da2d5e`), before any Phi at the new η or for state 11110.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia). All-off reuses the already-committed `joint_cut_00000` solver.

**Scores: H1, H2 supported; H3, H4, H5 refuted (2 of 5).**

| case | η | state | predicted ε* | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| Z17 | 0.17 | 00000 | 0.4855505640 | (0.4855500000, 0.4855509766] | 1.33329 |
| Z206 | 0.206 | 00000 | 0.4847407082 | (0.4847400000, 0.4847409766] | 1.33330 |
| L17 | 0.17 | 11110 | 0.4749513153 | no MIP-type change in (0.47395, 0.47595] | — |
| L18 | 0.18 | 11110 | 0.4745022673 | no MIP-type change in (0.47350, 0.47550] | — |

- **H1 SUPPORTED.** Z17: predicted place 0.4855505640 lies in (0.4855500000, 0.4855509766]; zeros-class 0.4782527673 and ones-class 0.4951615849 do not; jump 1.33329 (4/3 within 2%). Values: 0.007082715 → 0.009443289.
- **H2 SUPPORTED.** Z206: predicted place 0.4847407082 lies in (0.4847400000, 0.4847409766]; zeros-class 0.4777737955 and ones-class 0.4936266789 do not; jump 1.33330. Values: 0.007272725 → 0.009696733.
- **H3 REFUTED.** L17 had no MIP-type change in its window. The MIP is a 2-part cut of rows 0, 1 and 2 at both ends, not a 2-part cut of one remaining light voter changing to the 5-part full partition. Scores at the window ends are slightly below zero: −0.000255381 → −0.000216063.
- **H4 REFUTED.** L18 is the same: a 2-part cut of rows 0, 1 and 2 throughout, scores −0.000261289 → −0.000221689. No up-step.
- **H5 REFUTED.** Z17 and Z206 have the predicted MIP types (4-part rows 2, 3, 4, then 5-part full). L17 and L18 do not, so H5, which required all four, is refuted.

## Post-hoc (not scored, written after H3 and H4 failed)

At both L17 window ends and both L18 window ends the cheapest cut is already a 2-part cut whose cut rows are 0, 1 and 2 (the source, the heavy voter, and one light voter), and the score is slightly negative. I did not search outside the starting windows.

## Limits

- One rule, two states, four cases.
- The all-off tests are new η of an already-committed formula. The 11110 formula was a new table-ratio generalization and failed as written.
