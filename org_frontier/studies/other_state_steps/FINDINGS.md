# The ones-class position is exact for 01111 and 10000 at η = 0.40, but 01111 sits slightly early at η = 0.15, and the zeros-class formula has no step in 10000 or 00000

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ. Hypotheses committed first (`edb5bd4381381881696374bd8055a95821fb2a0e`).
Results: `results/results.json` (pre-registered). Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, bisection, and scoring only).

**Scores: H2, H3 supported; H1, H4, H5 refuted (2 of 5 supported).**

| case | η | state | class | predicted ε* | window result | jump factor |
|---|---|---|---|---|---|---|
| A15 | 0.15 | 01111 | ones | 0.4960177 | bracket (0.4959693, 0.4959700], not containing the prediction | 3.99978 |
| A40 | 0.40 | 01111 | ones | 0.4913043 | bracket (0.4913036, 0.4913043] | 3.99998 |
| B40 | 0.40 | 10000 | ones | 0.4913043 | bracket (0.4913036, 0.4913043] | 3.99998 |
| B15-ones | 0.15 | 10000 | ones | 0.4960177 | no up-step (ratio 0.9497) | — |
| B15-zeros | 0.15 | 10000 | zeros | 0.4790247 | no up-step (ratio 0.9987) | — |
| C15 | 0.15 | 00000 | zeros | 0.4790247 | no up-step (ratio 0.9987) | — |
| C30 | 0.30 | 00000 | zeros | 0.4809955 | no up-step (ratio 0.9986) | — |
| C40 | 0.40 | 00000 | zeros | 0.4892857 | no up-step (ratio 0.9985) | — |

- **H1 REFUTED.** A40 held: bracket (0.4913036, 0.4913043] contains 0.4913043, jump 3.99998, MIP is a 2-part cut of one weight-1 party's outputs (row 2) then the 5-part full partition, same as 11111 at this η in #1181. A15 had a jump of 3.99978 and the same MIP type (row 4 then 5-part), but the bracket (0.4959693, 0.4959700] does not contain the predicted 0.4960177 (it sits about 4.8 × 10⁻⁵ earlier). The all-on state's bracket at this η in #1181 was (0.4960169, 0.4960177]. H1 required both cases, so it is refuted.
- **H2 SUPPORTED.** B40's bracket is (0.4913036, 0.4913043], jump 3.99998, MIP row 2 then 5-part. Same position as A40 and as 11111 in #1181. Values 0.001067145 → 0.004268556.
- **H3 SUPPORTED.** B15-ones has no up-step in the ones-class window (0.002854395 → 0.002710785, ratio 0.9497). The MIP is already the 5-part full partition on both sides. Not fully prospective (see hypotheses.md).
- **H4 REFUTED.** B15-zeros has no up-step in the zeros-class window (0.000808264 → 0.000807184, ratio 0.9987). The MIP is a 2-part cut of one weight-1 party (row 2) on both sides.
- **H5 REFUTED.** C15, C30 and C40 all have no up-step (ratios 0.9987, 0.9986, 0.9985). At all three, the MIP is a 4-part partition cutting rows 2, 3 and 4 (the three weight-1 parties) on both sides of the window. Values: C15 0.007145213 → 0.007135672; C30 0.006297230 → 0.006288668; C40 0.003256390 → 0.003251627.

## Post-hoc (not scored, written after H4 and H5 failed)

- At η = 0.15, state 10000 is still a 2-part single-party cut at the high end of the zeros-class window (ε = 0.4791247, Φ = 0.000807184) and is already a 5-part full partition at the low end of the ones-class window (ε = 0.4959177, Φ = 0.002854395). Both points were pre-registered window ends, not a new scan. A step therefore sits between 0.4791247 and 0.4959177, at neither predicted position. I did not bisect that interval.
- State 00000's 4-part MIP (rows 2, 3, 4) is a joint cut of the three weight-1 parties, the kind of cut flagged in the `weighted_step_test` backlog. I did not search for where 00000 itself steps.

## Limits
- One rule, four parties, three η, three states.
- A15's miss is a position miss only: jump size and MIP type were as predicted.
- The zeros-class formula remains exploratory and, on these cases, had no step in the ±10⁻⁴ window.
