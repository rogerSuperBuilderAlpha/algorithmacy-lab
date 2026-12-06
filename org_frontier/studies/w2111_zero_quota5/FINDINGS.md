# The exact-zero stop does not hold at quota 5 (2 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of nine states of (2,1,1,1) quota 5 at η = 0.20, ε = 0.465. Hypotheses committed first (`28a67675a6ba3b97b7f1daa327af67c028291b34`), before any Phi at this quota and this (η, ε) of this rule. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, the exact-zero test, the stop-cut identity, and the full-walk minimum only). No Phi was recomputed after that.

**Scores: H1, H2, and H3 refuted; H4 and H5 supported (2 of 5).**

The eight "opposite-light" states and the contrast state 11011 are the same nine states as in the companion quota-2, quota-3, and quota-4 studies.

| state | kind | stop | Φ | nphi | stop cut (rows / parts) | true-min position (nphi) | later cheaper |
|---|---|---|---|---|---|---|---|
| 11110 | one-light-off | 1 | −0.004614069351 | −0.001153517338 | [1, 2, 3, 4] / [[0], [1, 2, 3, 4]] | 152 (−0.006107317222) | yes |
| 11101 | one-light-off | 1 | −0.004614069351 | −0.001153517338 | [1, 2, 3, 4] / [[0], [1, 2, 3, 4]] | 301 (−0.006107317222) | yes |
| 00001 | opposite-light | 24 | −0.000268698255 | −0.000044783042 | [0, 1, 2] / [[0, 1, 2], [3, 4]] | 152 (−0.000992439049) | yes |
| 00010 | opposite-light | 24 | −0.000268698255 | −0.000044783042 | [0, 1, 2] / [[0, 1, 2], [3, 4]] | 301 (−0.000992439049) | yes |
| 01101 | opposite-light | 1 | −0.004614069351 | −0.001153517338 | [1, 2, 3, 4] / [[0], [1, 2, 3, 4]] | 298 (−0.001462496040) | yes |
| 01110 | opposite-light | 1 | −0.004614069351 | −0.001153517338 | [1, 2, 3, 4] / [[0], [1, 2, 3, 4]] | 155 (−0.001462496040) | yes |
| 10001 | opposite-light | 24 | −0.001653527723 | −0.000275587954 | [0, 1, 2] / [[0, 1, 2], [3, 4]] | 152 (−0.006107317222) | yes |
| 10010 | opposite-light | 24 | −0.001653527723 | −0.000275587954 | [0, 1, 2] / [[0, 1, 2], [3, 4]] | 301 (−0.006107317222) | yes |
| 11011 | contrast | 1 | −0.004614069351 | −0.001153517338 | [1, 2, 3, 4] / [[0], [1, 2, 3, 4]] | 45 (−0.006107317222) | yes |

- **H1 REFUTED.** The prediction was that 11110 and 11101 would stop at a cut with Φ = 0. Both stop at a clearly negative cut, with Φ = −0.004614069351, not at 0.
- **H2 REFUTED.** The prediction was that those two states would stop at position 23, with rows [3, 4] and parts [[0, 1, 2], [3, 4]]. Both stop at position 1, with rows [1, 2, 3, 4] and parts [[0], [1, 2, 3, 4]].
- **H3 REFUTED.** The prediction was that the other six opposite-light states would also stop at Φ = 0 at position 23 and the same joint cut of lights 3 and 4. None of them do. 01101 and 01110 stop at position 1 with Φ = −0.004614069351 and rows [1, 2, 3, 4]. 00001, 00010, 10001, and 10010 stop at position 24 with a slightly negative score and rows [0, 1, 2].
- **H4 SUPPORTED.** In 11011, `sia` does not stop at a cut with Φ = 0: it stops at position 1 with Φ = −0.004614069351.
- **H5 SUPPORTED.** In both 11110 and 11101, a later cut is cheaper than the reported cut. The unique minima are at positions 152 and 301 (`n_at_min` = 1 in each).

## Post-hoc (not scored)

At quota 5, the walk does not stop at the exact-zero joint cut of lights 3 and 4. In 11110, 11101, 01101, 01110, and 11011, it stops at the first cut, a two-part cut that isolates node 0 (S) from the four voters, with Φ = −0.004614069351. The remaining four opposite-light states stop at position 24, on the other side of the two-part split of lights 3 and 4 (rows [0, 1, 2]), with a slightly negative score: 00001 and 00010 at Φ = −0.000268698255, and 10001 and 10010 at Φ = −0.001653527723. Those four share one cause-side ratio at the stop cut, 0.9951, which equals 4ε(1 − ε). The five states that stop at position 1 do not share one cause-side ratio: 01101 and 01110 have 1.06496; 11110, 11101, and 11011 have 6.5536. This study did not record the score of position 23 itself at quota 5.

## Limits

- One rule, one new quota, one (η, ε), nine states.
- A miss on H1 or H3 is a finding about quota 5, not a reason to search other ε.
- No closed formula is claimed for when the joint cut of two opposite lights has score exactly zero, or for when the walk stops at the first cut.
